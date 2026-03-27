import re

with open('template.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Replace relative paths to absolute a8 paths to keep css and images working
html = html.replace('href="/campus/', 'href="https://www.a8.net/campus/')
html = html.replace('src="/campus/', 'src="https://www.a8.net/campus/')

new_content = """
<h1>A8.net会員向け：WEB広告アフィリエイト完全攻略ガイド</h1>

<div class="main-image"><img src="https://placehold.co/800x450/32373c/FFFFFF/png?text=Web+Ads+Guide" alt="WEB広告アフィリエイト完全攻略ガイド" style="width:100%; border-radius:8px;"></div>

<div class="editorContents">
    <div style="background: #f4f6f9; padding: 25px; border-radius: 8px; margin-bottom: 40px; border-left: 5px solid #009944;">
        <p style="margin-bottom: 10px; font-size: 1.1em;"><strong>記事の監修：けいぞう（@affizou1）</strong></p>
        <p style="margin-bottom: 10px; font-weight: bold;">株式会社けいぞう 代表取締役。</p>
        <p style="font-size: 0.95em; line-height: 1.6;">1976年12月生まれ、埼玉育ち。１６年間で様々な副業を実践、アフィリエイトが軌道に乗り４０歳の誕生日に計画的に独立。<br>
        無借金・黒字経営。従業員なし・ＰＣ１台、自由で身軽な生活を送っている。</p>
    </div>

    <p style="font-size: 1.1em; line-height: 1.8; margin-bottom: 40px;">SEOより早く結果を出せる「攻め」の集客手法ですが、広告費を使うため<strong><span style="color:#e60012;">「赤字リスク」と「規約違反による提携解除リスク」</span></strong>が伴います。<br>
    以下のポイントを押さえ、安全かつ確実に成果を伸ばしましょう。</p>

    <!-- Section 1 -->
    <h2><span id="section1">1. 基礎知識とあなたの「適性」</span></h2>
    <p>SEO（ブログ等）が「時間をかける」のに対し、広告運用は<strong>「スピード重視で、お金でアクセスを買い、データを検証する」</strong>手法です。</p>
    <div style="background: #fff; border: 2px solid #ddd; padding: 20px; border-radius: 8px; margin: 20px 0;">
        <ul style="list-style: none; padding-left: 0; margin-bottom: 0;">
            <li style="margin-bottom: 15px; padding-left: 30px; position: relative;"><span style="color:#009944; position: absolute; left: 0; font-weight: bold;">〇</span> <strong>向いている人:</strong> 数字・データ分析が好き、少額でのテスト・検証を淡々と繰り返せる、管理画面の操作が苦にならない。</li>
            <li style="padding-left: 30px; position: relative;"><span style="color:#e60012; position: absolute; left: 0; font-weight: bold;">×</span> <strong>向いていない人:</strong> 1円の赤字も許せない、規約やルールの確認が面倒、LPや「計測」について学ぶ気がない。</li>
        </ul>
    </div>
    
    <div style="text-align:center; margin: 30px 0;"><img src="https://placehold.co/750x350/e8f4fd/333333/png?text=Target+Audience+and+Aptitude" style="max-width:100%; height:auto;" alt=""></div>

    <!-- Section 2 -->
    <h2><span id="section2">2. 【最重要】案件選びと出稿前の必須チェック</span></h2>
    <p>初心者は「報酬が高すぎる案件」や「条件が厳しい案件」を避け、成果地点のハードルが低いもの（無料登録や初回お試しなど）を選ぶのが鉄則です。<br>
    出稿前は以下のルールを必ず確認してください。</p>
    
    <div style="background: #fee; padding: 20px; border-radius: 8px; margin: 20px 0;">
        <p style="color: #e60012; font-weight: bold; margin-bottom: 15px;">⚠️ これを見落とすと「全件非承認」や「アカウント停止」になります</p>
        <ul style="margin-bottom: 0;">
            <li style="margin-bottom: 10px;"><strong>出稿可否:</strong> そもそもリスティング/AD出稿は許可されているか？</li>
            <li style="margin-bottom: 10px;"><strong>商標ルール:</strong> 企業名や商品名（指名キーワード）での出稿はOKかNGか？</li>
            <li style="margin-bottom: 10px;"><strong>LP直リンク:</strong> 広告から広告主サイトへ直接飛ばしてよいか？自前LP（クッションページ）が必須か？</li>
            <li style="margin-bottom: 10px;"><strong>広告文の制限:</strong> 使用NGな表現、または必須の文言はあるか？</li>
            <li><strong>成果・否認条件:</strong> 何で成果となり、どんな場合にキャンセルされるか？</li>
        </ul>
    </div>

    <!-- Section 3 -->
    <h2><span id="section3">3. 主要な広告媒体の特徴と選び方</span></h2>
    <p>ターゲット層や商材に合わせて、最適な広告媒体を選びます。</p>
    
    <div style="overflow-x:auto; margin: 30px 0;">
        <table style="width:100%; border-collapse: collapse; min-width: 600px;">
            <thead>
                <tr style="background:#32373c; color: #fff;">
                    <th style="border:1px solid #ddd; padding:15px;">媒体名</th>
                    <th style="border:1px solid #ddd; padding:15px;">ターゲット層・特徴</th>
                    <th style="border:1px solid #ddd; padding:15px;">やりがちなミス・注意点</th>
                    <th style="border:1px solid #ddd; padding:15px;">相性の良い商材</th>
                </tr>
            </thead>
            <tbody>
                <tr style="background:#fff;">
                    <td style="border:1px solid #ddd; padding:15px;"><strong>Google検索</strong></td>
                    <td style="border:1px solid #ddd; padding:15px;">悩み顕在層（自ら検索する人）</td>
                    <td style="border:1px solid #ddd; padding:15px;">部分一致による意図せぬ商標出稿</td>
                    <td style="border:1px solid #ddd; padding:15px;">お悩み解決、比較、緊急性が高いもの</td>
                </tr>
                <tr style="background:#f9f9f9;">
                    <td style="border:1px solid #ddd; padding:15px;"><strong>Yahoo!検索</strong></td>
                    <td style="border:1px solid #ddd; padding:15px;">年齢層高め、PCユーザー多め</td>
                    <td style="border:1px solid #ddd; padding:15px;">Googleのコピペによる審査落ち（掲載面審査が厳しめ）</td>
                    <td style="border:1px solid #ddd; padding:15px;">金融、保険、健康食品（中高年向け）</td>
                </tr>
                <tr style="background:#fff;">
                    <td style="border:1px solid #ddd; padding:15px;"><strong>Meta（FB/IG）</strong></td>
                    <td style="border:1px solid #ddd; padding:15px;">潜在層（タイムライン閲覧中）</td>
                    <td style="border:1px solid #ddd; padding:15px;">ターゲット絞りすぎによるデータ不足、過度な表現でのBAN</td>
                    <td style="border:1px solid #ddd; padding:15px;">コスメ、美容、アパレル、マンガ</td>
                </tr>
                <tr style="background:#f9f9f9;">
                    <td style="border:1px solid #ddd; padding:15px;"><strong>TikTok</strong></td>
                    <td style="border:1px solid #ddd; padding:15px;">10〜30代中心、テンポ重視</td>
                    <td style="border:1px solid #ddd; padding:15px;">静止画や「広告っぽい動画」の使い回し</td>
                    <td style="border:1px solid #ddd; padding:15px;">美容、エンタメアプリ、若年層向け</td>
                </tr>
                <tr style="background:#fff;">
                    <td style="border:1px solid #ddd; padding:15px;"><strong>ディスプレイ</strong></td>
                    <td style="border:1px solid #ddd; padding:15px;">ニュース・ブログ閲覧者</td>
                    <td style="border:1px solid #ddd; padding:15px;">配信面の精査怠慢による無駄クリックの量産</td>
                    <td style="border:1px solid #ddd; padding:15px;">リターゲティング、広く認知させたいもの</td>
                </tr>
            </tbody>
        </table>
    </div>

    <!-- Section 4 -->
    <h2><span id="section4">4. 運用スタート：LP設計・計測・少額テストの鉄則</span></h2>
    
    <h3 style="margin-top: 30px; border-bottom: 2px solid #009944; padding-bottom: 10px;">💡 LP・導線設計のポイント</h3>
    <ul>
        <li><strong>一貫性が命:</strong> 広告文（例：無料！）とLPの内容（例：月額980円）にズレがあると即離脱されます。</li>
        <li><strong>クリーンな表現を:</strong> 「絶対に痩せる」「根拠のないNo.1」など、景表法や薬機法に触れる誇大表現は厳禁です。</li>
    </ul>

    <h3 style="margin-top: 30px; border-bottom: 2px solid #009944; padding-bottom: 10px;">📊 計測・API設定（絶対避けて通れない道）</h3>
    <ul>
        <li><strong>テストCVを必ず行う:</strong> 配信前に自分の環境でテストクリックし、A8.netと媒体の両方の管理画面に数字が反映されるか確認してください。</li>
        <li><strong>コンバージョンAPIの活用:</strong> A8.netで発生した成果データを広告媒体側に送り返すことで、AIによる最適化（機械学習）の精度が上がります。</li>
    </ul>

    <h3 style="margin-top: 30px; border-bottom: 2px solid #009944; padding-bottom: 10px;">🧪 少額テストの正しいやり方</h3>
    <p>いきなり大金をつぎ込むのはギャンブルです。</p>
    <div style="background: #f4f6f9; padding: 20px; border-radius: 8px; margin: 20px 0;">
        <ul style="margin-bottom: 0;">
            <li style="margin-bottom: 10px;"><strong>予算:</strong> 1日1,000円〜3,000円程度でスタート。</li>
            <li style="margin-bottom: 10px;"><strong>構成:</strong> 広告グループ（訴求軸）は2〜3個に絞り、予算の分散を防ぐ。</li>
            <li style="margin-bottom: 10px;"><strong>判断:</strong> 1日だけのデータで一喜一憂せず、最低でも「目標獲得単価（CPA）の1〜2倍の費用」を使うまでは様子を見る。</li>
            <li><strong>改善の順番:</strong> ①計測確認 ＞ ②配信面（無駄の除外） ＞ ③キーワード/オーディエンス ＞ ④クリエイティブ ＞ ⑤LP</li>
        </ul>
    </div>
    
    <div style="text-align:center; margin: 30px 0;"><img src="https://placehold.co/750x350/e8f4fd/333333/png?text=Testing+%26+Optimization+Cycle" style="max-width:100%; height:auto;" alt=""></div>

    <!-- Section 5 -->
    <h2><span id="section5">5. 初心者がやりがちな失敗まとめ</span></h2>
    <p>これらに当てはまらないよう、常に意識して運用しましょう。</p>
    
    <div style="border: 2px solid #e60012; padding: 20px; border-radius: 8px; margin: 20px 0; background: #fff;">
        <ul style="margin-bottom: 0;">
            <li style="margin-bottom: 15px;"><strong>ルール違反:</strong> 否認条件や商標ルールを読まずに出稿し、非承認や提携解除になる。</li>
            <li style="margin-bottom: 15px;"><strong>データ不足:</strong> 1日分のデータだけで良し悪しを判断したり、中間指標（LP到達率など）を見ずにCV数だけで判断してしまう。</li>
            <li style="margin-bottom: 15px;"><strong>予算の垂れ流し:</strong> 撤退ラインを決めず、「明日こそ売れるかも」と赤字を放置する。配信面を広げすぎて無駄クリックを量産する。</li>
            <li><strong>承認率の軽視:</strong> 獲得単価（CPA）が良くても、最終的な承認率が低く結果的に赤字になる。</li>
        </ul>
    </div>
    
    <div style="margin-top: 50px; text-align: center;">
        <a href="https://pub.a8.net/a8v2/asMailAuthenticationAction.do?action=default" style="display: inline-block; background: #00a400; color: #fff; padding: 15px 40px; border-radius: 30px; font-weight: bold; font-size: 1.2em; text-decoration: none; box-shadow: 0 4px 6px rgba(0,0,0,0.1);">A8.netで広告運用を始める</a>
    </div>

</div>
"""

# We need to replace string from <div class="contentsWrap"> to </div><!--contentsWrap-->
start_tag = '<div class="contentsWrap">'
end_tag = '</div><!--contentsWrap-->'

start_idx = html.find(start_tag) + len(start_tag)
end_idx = html.find(end_tag)

if start_idx != -1 and end_idx != -1:
    new_html = html[:start_idx] + '\n' + new_content + '\n' + html[end_idx:]
    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(new_html)
    print("Successfully created index.html")
else:
    print("Tags not found")
