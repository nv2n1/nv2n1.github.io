---
title: "perlcn(1)"
name: "perlcn"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perlcn/"
description: "perlcn – 简体中文 Perl 指南"
---

<p>perlcn – 简体中文 Perl 指南</p> <h2>DESCRIPTION</h2>
<p>欢迎来到 Perl 的天地!</p>
<p>从 5.8.0 版开始, Perl 具备了完善的 Unicode (统一码) 支持, 也连带支持了许多拉丁语系以外的编码方式; CJK (中日韩) 便是其中的一部分. Unicode 是国际性的标准, 试图涵盖世界上所有的字符: 西方世界, 东方世界, 以及两者间的一切 (希腊文, 叙利亚文, 阿拉伯文, 希伯来文, 印度文, 印地安文, 等等). 它也容纳了多种操作系统与平台 (如 PC 及麦金塔).</p>
<p>Perl 本身以 Unicode 进行操作. 这表示 Perl 内部的字符串数据可用 Unicode 表示; Perl 的函数与运算符 (例如正则表达式匹配) 也能对 Unicode 进行操作. 在输入及输出时, 为了处理以 Unicode 之前的编码方式储存的数据, Perl 提供了 Encode 这个模块, 可以让你轻易地读写使用旧有的编码格式的数据.</p>
<p>Encode 扩展模块支持下列简体中文的编码方式 ('gb2312' 表示 'euc-cn'):</p>

<pre>    euc-cn      Unix 扩展字符集, 也就是俗称的国标码
    gb2312-raw  未经处理的 (低比特) GB2312 字符表
    gb12345     未经处理的中国用繁体中文编码
    iso-ir-165  GB2312 + GB6345 + GB8565 + 新增字符
    cp936       字码页 936, 也可以用 'GBK' (扩充国标码) 指明
    hz          7 比特逸出式 GB2312 编码
</pre>
<p>举例来说, 将 EUC-CN 编码的文件转成 Unicode, 只需输入以下命令:</p>

<pre>    perl -Mencoding=euc-cn,STDOUT,utf8 -pe1 &lt; file.euc-cn &gt; file.utf8
</pre>
<p>Perl 也内附了 &quot;piconv&quot;, 一个完全以 Perl 写成的字符转换工具程序, 用法如下:</p>

<pre>    piconv -f euc-cn -t utf8 &lt; file.euc-cn &gt; file.utf8
    piconv -f utf8 -t euc-cn &lt; file.utf8 &gt; file.euc-cn
</pre>
<p>另外, 利用 encoding 模块, 你可以轻易写出以字符为单位的代码, 如下所示:</p>

<pre>    #!/usr/bin/env perl
    # 启动 euc-cn 字串解析; 标准输出入及标准错误都设为 euc-cn 编码
    use encoding 'euc-cn', STDIN =&gt; 'euc-cn', STDOUT =&gt; 'euc-cn';
    print length(&quot;骆驼&quot;);      #  2 (双引号表示字符)
    print length('骆驼');      #  4 (单引号表示字节)
    print index(&quot;谆谆教诲&quot;, &quot;蛔唤&quot;); # -1 (不包含此子字符串)
    print index('谆谆教诲', '蛔唤'); #  1 (从第二个字节开始)
</pre>
<p>在最后一列例子里, &quot;谆&quot; 的第二个字节与 &quot;谆&quot; 的第一个字节结合成 EUC-CN 码的 &quot;蛔&quot;; &quot;谆&quot; 的第二个字节则与 &quot;教&quot; 的第一个字节结合成 &quot;唤&quot;. 这解决了以前 EUC-CN 码匹配处理上常见的问题.</p> <h3>额外的中文编码</h3>
<p>如果需要更多的中文编码, 可以从 CPAN (&lt;https://www.cpan.org/&gt;) 下载 Encode::HanExtra 模块. 它目前提供下列编码方式:</p>

<pre>    gb18030     扩充过的国标码, 包含繁体中文
</pre>
<p>另外, Encode::HanConvert 模块则提供了简繁转换用的两种编码:</p>

<pre>    big5-simp   Big5 繁体中文与 Unicode 简体中文互转
    gbk-trad    GBK 简体中文与 Unicode 繁体中文互转
</pre>
<p>若想在 GBK 与 Big5 之间互转, 请参考该模块内附的 b2g.pl 与 g2b.pl 两个程序, 或在程序内使用下列写法:</p>

<pre>    use Encode::HanConvert;
    $euc_cn = big5_to_gb($big5); # 从 Big5 转为 GBK
    $big5 = gb_to_big5($euc_cn); # 从 GBK 转为 Big5
</pre> <h3>进一步的信息</h3>
<p>请参考 Perl 内附的大量说明文件 (不幸全是用英文写的), 来学习更多关于 Perl 的知识, 以及 Unicode 的使用方式. 不过, 外部的资源相当丰富:</p> <h3>提供 Perl 资源的网址</h3>
<dl> 
<dt>&lt;https://www.perl.org/&gt;</dt> 

</dl>
<p>Perl 的首页</p>
<dl> 
<dt>&lt;https://www.perl.com/&gt;</dt> 
<dd>由 Perl 基金会运营的文章辑录</dd> 
<dt>&lt;https://www.cpan.org/&gt;</dt> 
<dd>Perl 综合典藏网 (Comprehensive Perl Archive Network)</dd> 
<dt>&lt;https://lists.perl.org/&gt;</dt> 
<dd>Perl 邮递论坛一览</dd>
</dl> <h3>学习 Perl 的网址</h3>
<dl> 
<dt>&lt;http://www.oreilly.com.cn/index.php?func=booklist&amp;cat=68&gt;</dt> 
<dd>简体中文版的欧莱礼 Perl 书藉</dd>
</dl> <h3>Perl 使用者集会</h3>
<dl> 
<dt>&lt;https://www.pm.org/groups/asia.html&gt;</dt> 
<dd>中国 Perl 推广组一览</dd>
</dl> <h3>Unicode 相关网址</h3>
<dl> 
<dt>&lt;https://www.unicode.org/&gt;</dt> 
<dd>Unicode 学术学会 (Unicode 标准的制定者)</dd> 
<dt>&lt;https://www.cl.cam.ac.uk/%7Emgk25/unicode.html&gt;</dt> 
<dd>Unix/Linux 上的 UTF-8 及 Unicode 常见问题解答</dd>
</dl> <h2>SEE ALSO</h2>
<p>Encode, Encode::CN, encoding, perluniintro, perlunicode</p> <h2>AUTHORS</h2>
<p>Jarkko Hietaniemi &lt;jhi@iki.fi&gt;</p>
<p>Audrey Tang (唐凤) &lt;audreyt@audreyt.org&gt;</p>
<p>Sizhe Zhao &lt;prc.zhao@outlook.com&gt;</p>
