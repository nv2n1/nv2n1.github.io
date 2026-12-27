---
title: "perljp(1)"
name: "perljp"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perljp/"
description: "perljp – 日本語 Perl ガイド"
---

<p>perljp – 日本語 Perl ガイド</p> <h2>説明</h2>
<p>Perl の世界へようこそ!</p>
<p>Perl 5.8.0 より、Unicodeサポートが大幅に強化され、その結果ラテン文字以外の文字コードのサポートが CJK (中国語、日本語、ハングル)を含めて加わりました。Unicodeは世界中の文字を一つの文字コードで扱うことを目指した標準規格であり、東から西、はたまたその間の文字（ギリシャ文字、キリール文字、アラビア文字、ヘブライ文字、ディーヴァナガーリ文字、などなど）や、これまではOSベンダーが独自に定めていた文字(PCおよびMacintosh)がすでに含まれています。</p>
<p>Perl 自身は Unicode で動作します。Perl スクリプト内の文字列リテラルや正規表現は Unicode を前提としています。そして入出力のためには、これまで使われてきたさまざまな文字コードに対応するモジュール、「 Encode 」が標準装備されており、Unicode とこれらの文字コードの相互変換も簡単に行えるようになっています。</p>
<p>現時点で Encode がサポートする文字コードは以下のとおりです。</p>

<pre>  7bit-jis      AdobeStandardEncoding AdobeSymbol       AdobeZdingbat
  ascii             big5              big5-hkscs        cp1006
  cp1026            cp1047            cp1250            cp1251
  cp1252            cp1253            cp1254            cp1255
  cp1256            cp1257            cp1258            cp37
  cp424             cp437             cp500             cp737
  cp775             cp850             cp852             cp855
  cp856             cp857             cp860             cp861
  cp862             cp863             cp864             cp865
  cp866             cp869             cp874             cp875
  cp932             cp936             cp949             cp950
  dingbats          euc-cn            euc-jp            euc-kr
  gb12345-raw       gb2312-raw        gsm0338           hp-roman8
  hz                iso-2022-jp       iso-2022-jp-1     iso-8859-1
  iso-8859-10       iso-8859-11       iso-8859-13       iso-8859-14
  iso-8859-15       iso-8859-16       iso-8859-2        iso-8859-3
  iso-8859-4        iso-8859-5        iso-8859-6        iso-8859-7
  iso-8859-8        iso-8859-9        iso-ir-165        jis0201-raw
  jis0208-raw       jis0212-raw       johab             koi8-f
  koi8-r            koi8-u            ksc5601-raw       MacArabic
  MacCentralEurRoman  MacChineseSimp    MacChineseTrad    MacCroatian
  MacCyrillic       MacDingbats       MacFarsi          MacGreek
  MacHebrew         MacIcelandic      MacJapanese       MacKorean
  MacRoman          MacRomanian       MacRumanian       MacSami
  MacSymbol         MacThai           MacTurkish        MacUkrainian
  nextstep          posix-bc          shiftjis          symbol
  UCS-2BE           UCS-2LE           UTF-16            UTF-16BE
  UTF-16LE          UTF-32            UTF-32BE          UTF-32LE
  utf8              viscii
</pre>
<p>(全114種類)</p>
<p>例えば、文字コードFOOのファイルをUTF-8に変換するには、以下のようにします。</p>

<pre>    perl -Mencoding=FOO,STDOUT,utf8 -pe1 &lt; file.FOO &gt; file.utf8
</pre>
<p>また、Perlには、全部がPerlで書かれた文字コード変換ユーティリティ、piconvも付属しているので、以下のようにすることもできます。</p>

<pre>   piconv -f FOO -t utf8 &lt; file.FOO &gt; file.utf8
   piconv -f utf8 -t FOO &lt; file.utf8 &gt; file.FOO
</pre> <h3>(jcode.pl|Jcode.pm|JPerl) からの移行</h3>
<p>5.8以前の、スクリプトがEUC-JPであればリテラルだけは扱うことができました。また、入出力を扱うモジュールとしてはJcode.pmが( &lt;http://openlab.ring.gr.jp/Jcode/&gt; )、perl4用のユーティリティとしてはjcode.plがそれぞれ存在し、日本語の扱えるCGIでよく利用されていることを御存じの方も少なくないかと思われます。ただし、日本語による正規表現をうまく扱うことは不可能でした。</p>
<p>5.005以前のPerlには、日本語に特化したローカライズ版、Jperlが存在しました( &lt;http://homepage2.nifty.com/kipp/perl/jperl/index.html&gt; ※1)。また、Mac OS 9.x/Classic用のPerl、MacPerlの日本語版もMacJPerlとして存在してました。( &lt;https://habilis.net/macjperl/&gt; ).これらでは文字コードとしてEUC-JPに加えShift_JISもそのまま扱うことができ、また日本語による正規表現を扱うことも可能でした。</p>
<p>Perl5.8では、これらの機能がすべてPerl本体だけで実現できる上に、日本語のみならず上記114の文字コードをすべて、しかも同時に扱うことができます。さらに、CPANなどから新しい文字コード用のモジュールを入手することも簡単にできるようになっています。</p>
<p>※1: ホスティングサービスの終了により現在は閲覧できません。 Vector( &lt;https://www.vector.co.jp/soft/win95/util/se098198.html&gt; )からWindow用のバイナリを、CPAN( &lt;https://www.cpan.org/src/unsupported/4.036/jperl/&gt; )からperl4用のパッチを入手することができます。</p>
<ul> <li>入出力 <p>以下の例はいずれもShift_JISの入力をEUC-JPに変換して出力します。</p>  <pre>  # jcode.pl
  require &quot;jcode.pl&quot;;
  while(&lt;&gt;){
    jcode::convert(*_, 'euc', 'sjis');
    print;
  }
  # Jcode.pm
  use Jcode;
  while(&lt;&gt;){
        print Jcode-&gt;new($_, 'sjis')-&gt;euc;
  }
  # Perl 5.8
  use Encode;
  while(&lt;&gt;){
    from_to($_, 'shiftjis', 'euc-jp');
    print;
  }
  # Perl 5.8 - encoding を利用して
  use encoding 'euc-jp', STDIN =&gt; 'shiftjis';
  while(&lt;&gt;){
        print;
  }
    </pre> </li> <li>Jperl 互換スクリプト <p>いわゆる&quot;shebang&quot;を変更するだけで、Jperl用のscriptのほとんどは変更なしに利用可能だと思われます。</p>  <pre>   #!/path/to/jperl
   ↓
   #!/path/to/perl -Mencoding=euc-jp
    </pre> <p>詳しくは perldoc encoding を参照してください。</p> </li>
</ul> <h3>さらに詳しく</h3>
<p>Perlには膨大な資料が付属しており、Perlの新機能やUnicodeサポート、そしてEncodeモジュールの使用法などが細かく網羅されています（残念ながら、ほとんど英語ではありますが）。以下のコマンドでそれらの一部を閲覧することが可能です。</p>

<pre>  perldoc perlunicode # PerlのUnicodeサポート全般
  perldoc Encode      # Encodeモジュールに関して
  perldoc Encode::JP  # うち日本語文字コードに関して
</pre> <h3>Perl全般に関する URL</h3>
<dl> 
<dt>&lt;https://www.perl.org/&gt;</dt> 
<dd>Perl ホームページ</dd> 
<dt>&lt;https://www.perl.com/&gt;</dt> 
<dd>Perl 財団が営業する文章作品集</dd> 
<dt>&lt;https://www.cpan.org/&gt;</dt> 
<dd>CPAN (Comprehensive Perl Archive Network)</dd> 
<dt>&lt;https://metacpan.org/&gt;</dt> 
<dd>MetaCPAN CPANの検索エンジン</dd> 
<dt>&lt;https://lists.perl.org/&gt;</dt> 
<dd>Perl メーリングリスト集</dd> 
<dt>&lt;https://perldoc.jp/&gt;</dt> 
<dd>perldoc.jp Perl の公式ドキュメント、モジュールドキュメントの日本語訳</dd>
</dl> <h3>Perlの修得に役立つ URL</h3>
<dl> 
<dt>&lt;http://www.oreilly.com.cn/&gt;</dt> 
<dd>O'Reilly 社のPerl関連書籍(簡体字中国語)</dd> 
<dt>&lt;https://www.oreilly.co.jp/catalog/&gt;</dt> 
<dd>オライリー社のPerl関連書籍(日本語)</dd>
</dl> <h3>Perl に関する団体</h3>
<dl> 
<dt>&lt;https://www.pm.org/groups/asia.html&gt;</dt> 
<dd>アジア地域の Perl Mongers (Perlのユーザーグループ) 一覧</dd> 
<dt>&lt;https://japan.perlassociation.org&gt;</dt> 
<dd>一般社団法人Japan Perl Association (JPA) Perl技術及び文化の啓蒙・促進のための組織</dd>
</dl> <h3>Unicode関連のURL</h3>
<dl> 
<dt>&lt;https://www.unicode.org/&gt;</dt> 
<dd>Unicode コンソーシアム (Unicode規格の選定団体)</dd> 
<dt>&lt;https://www.cl.cam.ac.uk/%7Emgk25/unicode.html&gt;</dt> 
<dd>UTF-8 and Unicode FAQ for Unix/Linux</dd> 
<dt>&lt;https://wiki.kldp.org/Translations/html/UTF8-Unicode-KLDP/UTF8-Unicode-KLDP.html&gt;</dt> 
<dd>UTF-8 and Unicode FAQ for Unix/Linux (ハングル訳)</dd>
</dl> <h2>AUTHORS</h2>
<ul> <li>Jarkko Hietaniemi &lt;jhi@iki.fi&gt;</li> <li>Dan Kogai (小飼　弾) &lt;dankogai@dan.co.jp&gt;</li> <li>Shogo Ichinose (一野瀬　翔吾) &lt;shogo82148@gmail.com&gt;</li>
</ul>
