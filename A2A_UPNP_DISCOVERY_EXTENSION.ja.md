Network Working Group                                          H. Ukawa
Internet-Draft                                                  UAG Project
Intended status: Informational                           2026年12月2日
Expires: 2027年6月5日

      A2A 拡張：ローカルネットワーク上の A2A エージェントのための UPnP 発見
                      draft-ukawa-a2a-upnp-discovery-00

概要 (Abstract)

   Agent2Agent (A2A) プロトコルは、クライアントがエージェントの
   Agent Card を手にした後のやり取りを定めているが、ローカル
   ネットワーク上でエージェントを見つける方法は定めていない。
   本書は、Universal Plug and Play (UPnP) Device Architecture の
   発見の仕組みである Simple Service Discovery Protocol (SSDP) を
   使って、エージェントが自分を知らせ、クライアントがそれを発見・
   確認・登録し、その後利用するための A2A 拡張を定める。この拡張は
   A2A のメソッド、状態、本体フィールドを追加しない。発見した
   エージェントの利用は通常の A2A であり、アクセス制御は土台の
   プロトコルのセキュリティ方式に残る。

本書の位置づけ (Status of This Memo)

   本書は英語版 Internet-Draft の日本語訳である。内容に相違がある
   場合は英語版を正とする。

   Internet-Draft は作業文書であり、最長で6か月間有効である。
   いつでも更新・置き換え・廃止されうる。Internet-Draft を
   「進行中の作業」として以外に引用することは適切でない。

   この Internet-Draft は2027年6月5日に失効する。

目次 (Table of Contents)

   1.  はじめに
     1.1.  対象範囲
     1.2.  対象外
   2.  表記と用語
   3.  識別子
   4.  Agent Card での宣言
   5.  エージェント UUID
   6.  広告
   7.  発見
   8.  確認と登録
   9.  登録したエージェントの利用
   10. 生存確認、アドレス変更、削除
   11. バージョニング
   12. 任意機能
   13. セキュリティの考慮事項
   14. IANA の考慮事項
   15. 参照
     15.1. 引用参照 (Normative References)
     15.2. 参考参照 (Informative References)
   著者のアドレス

1.  はじめに

   Agent2Agent (A2A) プロトコル [A2A] は、クライアントと
   エージェントの間のメッセージとタスクのやり取りを標準化している。
   その前提として、クライアントはエージェントの場所を既に知って
   いる。Agent Card の発見は、既知のホスト上の well-known URI、
   レジストリ、または直接の設定による。しかし、家庭や小規模な
   オフィスで複数のマシンにエージェントが動いている利用者にとって、
   マシンごとのアドレスを知らない、あるいは入力したくない場合に、
   これらは助けにならない。

   本書は、その場合のための A2A 拡張を定める。この拡張に対応する
   エージェントは、UPnP Device Architecture の発見プロトコルである
   SSDP [UPnP-DA] を使って、民生機器が長年そうしてきたのと同じ
   方法で、ローカルネットワーク上に自分を知らせる。クライアントは
   その通知を探し、見つけたものを Agent Card と照らして確認し、
   登録して、以後は通常の A2A で利用する。

1.1.  対象範囲

   この拡張が扱うのは次のとおりである。

   o  エージェントがこの拡張への対応を宣言する方法 (4節)
   o  エージェントが自分を知らせる方法 (6節)
   o  クライアントが候補のエージェントを発見する方法 (7節)
   o  クライアントが候補を確認し登録する方法 (8節)
   o  登録のライフサイクル (10節)

1.2.  対象外

   o  この拡張は、RPC メソッド、タスクの状態、A2A 本体
      オブジェクトへのフィールドを追加しない。
   o  認証や認可を発見の層へ移さない。発見は、Agent Card その
      ものと同じく公開である。アクセス制御は、Agent Card で宣言
      されエージェントが強制するセキュリティ方式に残り、土台の
      A2A と同じである。
   o  サブネットを越える発見や、インターネット越しの発見は提供
      しない。SSDP はリンクローカルのマルチキャストプロトコルで
      ある。13節を参照のこと。

2.  表記と用語

   本書におけるキーワード "MUST"、"MUST NOT"、"REQUIRED"、
   "SHALL"、"SHALL NOT"、"SHOULD"、"SHOULD NOT"、
   "RECOMMENDED"、"NOT RECOMMENDED"、"MAY"、"OPTIONAL" は、
   すべて大文字で書かれている場合に限り、BCP 14 [RFC2119]
   [RFC8174] に記述されるとおりに解釈される。

   エージェント:
      この拡張に対応し、6節のとおり自分を知らせる A2A サーバ。

   クライアント:
      エージェントを発見し、後で使えるよう登録するソフトウェア。

   レジストリ:
      クライアントが保持する登録済みエージェントの一覧。その
      保存形式は実装ごとに決めるものであり、本書の対象外である。

   エージェント UUID:
      再起動やアドレス変更をまたいで、1つのエージェントの
      インストールを識別する UUID [RFC9562] (5節)。

3.  識別子

   この拡張は次の値で識別される。

   拡張 URI:
      https://awaku7.github.io/a2a-upnp-discovery/v1

   SSDP サービスタイプ:
      urn:ukawa.biz:service:a2a-agent:1

   版は両方の識別子に現れる。この拡張と後方互換でない変更は、
   新しい拡張 URI と新しいサービスタイプの版のもとで発行される
   (11節)。

4.  Agent Card での宣言

   この拡張に対応するエージェントは、Agent Card の
   "capabilities.extensions" の一覧に、AgentExtension オブジェクト
   として宣言する。

   {
     "capabilities": {
       "extensions": [
         {
           "uri":
             "https://awaku7.github.io/a2a-upnp-discovery/v1",
           "description":
             "Announces this agent on the local network via UPnP
              (SSDP) so clients can discover and register it.",
           "required": false,
           "params": {
             "serviceType": "urn:ukawa.biz:service:a2a-agent:1",
             "agentUuid": "3f6b2c90-6f5f-4c1e-9d3a-2b7f0a1c8e55"
           }
         }
       ]
     }
   }

   o  "required" は false でなければならない (MUST)。発見への
      対応が、A2A リクエスト自体の処理を変えることは決してない。
   o  "params.serviceType" は、そのエージェントが知らせる SSDP
      サービスタイプである (6節)。
   o  "params.agentUuid" はエージェント UUID である (5節)。
      エージェントの SSDP 通知で使われる UUID と一致しなければ
      ならない (MUST)。

   見つけた側が何を見つけたか分かるよう、適合するエージェントの
   Agent Card は、

   o  "protocolVersion" (A2A プロトコルの版) と "version"
      (エージェント実装の版) を含む、標準の A2A Agent Card で
      なければならない (MUST)。この2つは別の版であり、混同
      してはならない (MUST NOT)。
   o  "provider" でベンダーを示さなければならない (MUST)
      (例えば、その "organization" メンバー)。
   o  認証の要件を、土台の A2A と同様に "securitySchemes" と
      "securityRequirements" で宣言しなければならない (MUST)。

5.  エージェント UUID

   エージェントは、初回起動時に UUID を一度だけ生成して保存し、
   同じインストールでは再起動しても同じ UUID を使い続ける。

   クライアントは登録をアドレスではなく UUID に結びつける。
   アドレスは、例えば DHCP のもとで変わる。再発見した
   エージェントが以前に登録したものと同じかどうかは、UUID で
   判断する。

   エージェントを入れ直す、または保存した状態を消すと、新しい
   UUID になり、したがって新しい登録になる。これは意図した
   ことである。身元の継続性は、保存した状態の継続性である。

6.  広告

   エージェントは、UPnP Device Architecture [UPnP-DA] の発見の
   規則に従い、SSDP で自分を知らせる。

   o  起動時、エージェントは "NTS: ssdp:alive" を付けた NOTIFY
      リクエストを、マルチキャストアドレス 239.255.255.250 の
      ポート 1900 へ、短い間隔で数回送り、通知した有効期限が
      切れる前に繰り返す。"CACHE-CONTROL" の max-age は 1800 秒
      であるべきである (SHOULD)。
   o  終了時、エージェントは "NTS: ssdp:byebye" を付けた同じ
      通知を送る。
   o  "ST" ヘッダーフィールドがこの拡張のサービスタイプ、または
      "ssdp:all" である M-SEARCH リクエストを受けたら、SSDP の
      要求どおり、0 からそのリクエストの "MX" の値までの
      ランダムな遅延の後、送信元へユニキャストで応答する。

   通知と探索への応答には、次のヘッダーフィールドを入れる。

   o  "NT" (NOTIFY の場合) または "ST" (探索への応答の場合):
      サービスタイプ (3節)。
   o  "USN": "uuid:" の後にエージェント UUID が続き、"::" の
      後にサービスタイプが続いたもの。
   o  "LOCATION": エージェントの Agent Card の URL。すなわち、
      エージェントのベース URL 上の well-known な agent card
      URI。

   広告は、エージェントの設定で無効にできなければならない
   (MUST)。エージェントは、広告を出すネットワーク
   インターフェースやサブネットを設定で絞ることができ (MAY)、
   そのように設定された場合は、その制限に従わなければならず
   (MUST)、設定された範囲の外から来た探索に応答してはならない
   (MUST NOT)。

7.  発見

   クライアントは次の手順で候補のエージェントを発見する。

   o  クライアントは 239.255.255.250:1900 へ、"ST" にサービス
      タイプ、適切な "MX" を入れた M-SEARCH リクエストを送り、
      数秒間応答を集める。
   o  クライアントは応答をエージェント UUID で重複排除する。
      同じエージェントが複数のアドレスやインターフェースから
      応答することがあり、その場合は1つの候補に複数の場所を
      持たせて扱う。
   o  クライアントはそれに加えて、後から現れるエージェントに
      気づくため、"ssdp:alive" の通知を聞くこともできる (MAY)
      (12節)。

   発見の結果は候補である。登録ではなく、応答したものについて
   それ自体では何も証明しない (13節)。

8.  確認と登録

   ユーザーが選んだ各候補について、クライアントは、

   1.  通知された LOCATION から Agent Card を取得する。
   2.  カードが A2A Agent Card として解釈できること、この拡張を
       互換なメジャー版で宣言していること、"params.agentUuid"
       が発見時に得た UUID と一致することを確認する。
   3.  カードのフィンガープリント (カードの JSON 表現に対する
       SHA-256 [RFC6234]) を計算し、登録と一緒に保存する。後で
       取得したときにフィンガープリントが変わっていたら、
       使い続ける前にその変化をユーザーに示さなければならない
       (MUST)。これは SSH の初回接続時の確認で知られる
       「初回は信じて記録する」モデルである。
   4.  登録として、表示名、Agent Card の URL、エージェントの
       ベース URL、エージェント UUID、フィンガープリント、
       そしてそのエージェントに使う資格情報への参照
       (クライアントの資格情報ストア内の識別子) を保存する。

   資格情報そのものは、SSDP メッセージで運んではならず (MUST
   NOT)、発見や登録の一部として発見先のアドレスから要求したり
   送ったりしてはならず (MUST NOT)、登録の項目内に保存しても
   いけない (MUST NOT)。保存するのは参照だけである。

   発見で何も見つからない場合、クライアントはその旨をはっきり
   伝えるべきであり (SHOULD)、よくある原因 (エージェントが
   動いていない、広告が無効になっている、ファイアウォールが
   UDP ポート 1900 を塞いでいる、エージェントが別のサブネット
   にいる) を示すべきである (SHOULD)。

9.  登録したエージェントの利用

   登録したエージェントの利用は、そのベース URL に対する通常の
   A2A であり、認証はエージェントのカードが宣言するとおりに
   行う。この拡張は A2A のリクエストやレスポンスを一切変更
   しない。

   初回の利用では、クライアントはエージェントが応答することと
   認証が成功することを確認すべきであり (SHOULD)、失敗したら
   その旨をはっきり伝えるべきである (SHOULD)。登録した
   エージェントは以後、再発見なしに名前で使える。

10.  生存確認、アドレス変更、削除

   生存確認:
      クライアントは、探索のプローブや Agent Card の取得に基づ
      いて、各登録エージェントをオンラインまたはオフラインと
      表示できる (MAY)。"ssdp:byebye" の通知を受けてもオフライン
      とするだけであり、登録を削除してはならない (MUST NOT)。

   アドレス変更:
      起動時、または必要に応じて、クライアントは発見をやり直し、
      結果をエージェント UUID で登録と照合する。登録済みの UUID
      が新しいアドレスで現れたら、その登録について保存している
      URL を更新する。

   削除:
      登録の削除はユーザーの明示的な操作である。そのエージェント
      用に資格情報が保存されていた場合、クライアントはその資格
      情報も一緒に消すかどうかをユーザーに聞くべきである
      (SHOULD)。

11.  バージョニング

   拡張の版は、拡張 URI と SSDP サービスタイプで運ばれる。
   バージョン 1 が、本書が定める最初のリリースである。

   後方互換な追加 (新しい任意の "params" メンバー、新しい任意の
   挙動) は版を変えない。互換でない変更は新しい版として発行
   される。版の移行期間中、クライアントは現行と1つ前のサービス
   タイプの両方を探すべきであり (SHOULD)、エージェントは両方を
   通知できる (MAY)。

12.  任意機能

   出現の通知:
      "ssdp:alive" を聞くクライアントは、新しいエージェントが
      ネットワークに現れたときにユーザーへ知らせることができる。

   スキルの表示:
      クライアントは、発見したエージェントのカードにあるスキル
      を一覧でき、登録する前にそのエージェントに何ができるか
      ユーザーが分かる。

   インターフェースの選択:
      複数のネットワークを持つ環境では、発見に使うネットワーク
      インターフェースやサブネットをユーザーが選べる。6節の
      広告側の制限と対になる。

13.  セキュリティの考慮事項

   SSDP は平文のプロトコルで、認証がない。ローカルネットワーク
   上のどの機器でも、悪意のあるものを含め、エージェントとして
   名乗ることができる。したがって発見の出力は手がかりであり、
   身元の証明には決してならない。

   登録したエージェントへの信頼は、3つの組み合わせで成り立つ。
   Agent Card の内容 (4節)、取得のたびのフィンガープリントの
   継続性 (8節)、そして実際に使うときの土台 A2A における認証の
   成功である。なりすましのエージェントはユーザーの時間を無駄
   にできるが、ユーザーがそれを登録し資格情報を渡さない限り、
   仕事を受け取ることはない。だからこそ資格情報は発見の一部に
   ならない (8節)。

   この拡張における探索への応答はユニキャストのみであり、
   エージェントは設定された広告範囲の外からの探索に応答しない
   (6節)。SSDP には反射・増幅の悪用の長い歴史がある。この拡張の
   実装はそれに加わってはならず (MUST NOT)、通知や応答が
   インターネットへ届くような配置をしてはならない (MUST NOT)。

   ここで想定する脅威は、完全には信頼できないローカル
   ネットワークである。SSDP は既定ではサブネットを越えないし、
   この拡張の何ものも、エージェントをインターネットへ公開して
   安全にはしない。そのような公開は対象外であり、推奨しない
   (NOT RECOMMENDED)。

   土台 A2A の通信セキュリティに関する指針 (本番では HTTPS) は、
   A2A の通信そのものに適用され、この拡張によって変わらない。

14.  IANA の考慮事項

   本書に IANA への依頼事項はない。拡張 URI と SSDP サービス
   タイプは、IANA ではなく拡張の発行者が管理する名前空間に
   属する。

15.  参照

15.1.  引用参照 (Normative References)

   [A2A]        "Agent2Agent (A2A) Protocol Specification, Version
                1.0", Linux Foundation.
                <https://a2a-protocol.org/>

   [RFC2119]    Bradner, S., "Key words for use in RFCs to Indicate
                Requirement Levels", BCP 14, RFC 2119,
                DOI 10.17487/RFC2119, March 1997,
                <https://www.rfc-editor.org/info/rfc2119>.

   [RFC6234]    Eastlake 3rd, D. and T. Hansen, "US Secure Hash
                Algorithms (SHA and SHA-based HMAC and HKDF)",
                RFC 6234, DOI 10.17487/RFC6234, May 2011,
                <https://www.rfc-editor.org/info/rfc6234>.

   [RFC8174]    Leiba, B., "Ambiguity of Uppercase vs Lowercase in
                RFC 2119 Key Words", BCP 14, RFC 8174,
                DOI 10.17487/RFC8174, May 2017,
                <https://www.rfc-editor.org/info/rfc8174>.

   [RFC9562]    Davis, K., Peabody, B., and P. Leach, "Universally
                Unique IDentifiers (UUIDs)", RFC 9562,
                DOI 10.17487/RFC9562, May 2024,
                <https://www.rfc-editor.org/info/rfc9562>.

   [UPnP-DA]    UPnP Forum, "UPnP Device Architecture, Version 2.0",
                April 2020. (Discovery: Simple Service Discovery
                Protocol, SSDP.)

15.2.  参考参照 (Informative References)

   [A2A-EXT]    "Extensions in A2A", A2A Protocol documentation.
                <https://a2a-protocol.org/latest/topics/extensions/>

著者のアドレス (Author's Address)

   H. Ukawa
   UAG Project

   Email: hirofumi@ukawa.biz
