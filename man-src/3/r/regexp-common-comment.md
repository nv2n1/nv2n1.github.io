---
title: "Regexp::Common::comment(3)"
name: "regexp-common-comment"
section: "3"
letter: "r"
url: "/docs/linux/man/3-regexp-common-comment/"
description: "Regexp::Common::comment – provide regexes for comments."
---

<p>Regexp::Common::comment -- provide regexes for comments.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Regexp::Common qw /comment/;
    while (&lt;&gt;) {
        /$RE{comment}{C}/       and  print "Contains a C comment\n";
        /$RE{comment}{C++}/     and  print "Contains a C++ comment\n";
        /$RE{comment}{PHP}/     and  print "Contains a PHP comment\n";
        /$RE{comment}{Java}/    and  print "Contains a Java comment\n";
        /$RE{comment}{Perl}/    and  print "Contains a Perl comment\n";
        /$RE{comment}{awk}/     and  print "Contains an awk comment\n";
        /$RE{comment}{HTML}/    and  print "Contains an HTML comment\n";
    }
    use Regexp::Common qw /comment RE_comment_HTML/;
    while (&lt;&gt;) {
        $_ =~ RE_comment_HTML() and  print "Contains an HTML comment\n";
    }</code></pre><h2>DESCRIPTION</h2>
<p>Please consult the manual of Regexp::Common for a general description of the works of this interface.</p>
<p>Do not use this module directly, but load it via <i>Regexp::Common</i>.</p>
<p>This modules gives you regular expressions for comments in various languages.</p> <h3>THE LANGUAGES</h3>
<p>Below, the comments of each of the languages are described. The patterns are available as &quot;$RE{comment}{<i>LANG</i>}&quot;, foreach language <i>LANG</i>. Some languages have variants; it's described at the individual languages how to get the patterns for the variants. Unless mentioned otherwise, &quot;{-keep}&quot; sets $1, $2, $3 and $4 to the entire comment, the opening marker, the content of the comment, and the closing marker (for many languages, the latter is a newline) respectively.</p>
<dl> 
<dt>ABC</dt> 
<dd>Comments in <i>ABC</i> start with a backslash (&quot;\&quot;), and last till the end of the line. See &lt;http://homepages.cwi.nl/%7Esteven/abc/&gt;.</dd> 
<dt>Ada</dt> 
<dd>Comments in <i>Ada</i> start with &quot;--&quot;, and last till the end of the line.</dd> 
<dt>Advisor</dt> 
<dd><i>Advisor</i> is a language used by the HP product <i>glance</i>. Comments for this language start with either &quot;#&quot; or &quot;//&quot;, and last till the end of the line.</dd> 
<dt>Advsys</dt> 
<dd>Comments for the <i>Advsys</i> language start with &quot;;&quot; and last till the end of the line. See also &lt;http://www.wurb.com/if/devsys/12&gt;.</dd> 
<dt>Alan</dt> 
<dd><i>Alan</i> comments start with &quot;--&quot;, and last till the end of the line. See also &lt;http://w1.132.telia.com/~u13207378/alan/manual/alanTOC.html&gt;.</dd> 
<dt>Algol 60</dt> 
<dd>Comments in the <i>Algol 60</i> language start with the keyword &quot;comment&quot;, and end with a &quot;;&quot;. See &lt;http://www.masswerk.at/algol60/report.htm&gt;.</dd> 
<dt>Algol 68</dt> 
<dd>In <i>Algol 68</i>, comments are either delimited by &quot;#&quot;, or by one of the keywords &quot;co&quot; or &quot;comment&quot;. The keywords should not be part of another word. See &lt;http://westein.arb-phys.uni-dortmund.de/~wb/a68s.txt&gt;. With &quot;{-keep}&quot;, only $1 will be set, returning the entire comment.</dd> 
<dt>ALPACA</dt> 
<dd>The <i>ALPACA</i> language has comments starting with &quot;/*&quot; and ending with &quot;*/&quot;.</dd> 
<dt>awk</dt> 
<dd>The <i>awk</i> programming language uses comments that start with &quot;#&quot; and end at the end of the line.</dd> 
<dt>B</dt> 
<dd>The <i>B</i> language has comments starting with &quot;/*&quot; and ending with &quot;*/&quot;.</dd> 
<dt>BASIC</dt> 
<dd>There are various forms of BASIC around. Currently, we only support the variant supported by <i>mvEnterprise</i>, whose pattern is available as &quot;$RE{comment}{BASIC}{mvEnterprise}&quot;. Comments in this language start with a &quot;!&quot;, a &quot;*&quot; or the keyword &quot;REM&quot;, and end till the end of the line. See &lt;http://www.rainingdata.com/products/beta/docs/mve/50/ReferenceManual/Basic.pdf&gt;.</dd> 
<dt>Beatnik</dt> 
<dd>The esotoric language <i>Beatnik</i> only uses words consisting of letters. Words are scored according to the rules of Scrabble. Words scoring less than 5 points, or 18 points or more are considered comments (although the compiler might mock at you if you score less than 5 points). Regardless whether &quot;{-keep}&quot;, $1 will be set, and set to the entire comment. This pattern requires <i>perl 5.8.0</i> or newer.</dd> 
<dt>beta-Juliet</dt> 
<dd>The <i>beta-Juliet</i> programming language has comments that start with &quot;//&quot; and that continue till the end of the line. See also &lt;http://www.catseye.mb.ca/esoteric/b-juliet/index.html&gt;.</dd> 
<dt>Befunge-98</dt> 
<dd>The esotoric language <i>Befunge-98</i> uses comments that start and end with a &quot;;&quot;. See &lt;http://www.catseye.mb.ca/esoteric/befunge/98/spec98.html&gt;.</dd> 
<dt>BML</dt> 
<dd><i>BML</i>, or <i>Better Markup Language</i> is an HTML templating language that uses comments starting with &quot;&lt;?c_&quot;, and ending with &quot;c_?&gt;&quot;. See &lt;http://www.livejournal.com/doc/server/bml.index.html&gt;.</dd> 
<dt>Brainfuck</dt> 
<dd>The minimal language <i>Brainfuck</i> uses only eight characters, &quot;&lt;&quot;, &quot;&gt;&quot;, &quot;[&quot;, &quot;]&quot;, &quot;+&quot;, &quot;-&quot;, &quot;.&quot; and &quot;,&quot;. Any other characters are considered comments. With &quot;{-keep}&quot;, $1 is set to the entire comment.</dd> 
<dt>C</dt> 
<dd>The <i>C</i> language has comments starting with &quot;/*&quot; and ending with &quot;*/&quot;.</dd> 
<dt>C--</dt> 
<dd>The <i>C--</i> language has comments starting with &quot;/*&quot; and ending with &quot;*/&quot;. See &lt;http://cs.uas.arizona.edu/classes/453/programs/C--Spec.html&gt;.</dd> 
<dt>C++</dt> 
<dd>The <i>C++</i> language has two forms of comments. Comments that start with &quot;//&quot; and last till the end of the line, and comments that start with &quot;/*&quot;, and end with &quot;*/&quot;. If &quot;{-keep}&quot; is used, only $1 will be set, and set to the entire comment.</dd> 
<dt>C#</dt> 
<dd>The <i>C#</i> language has two forms of comments. Comments that start with &quot;//&quot; and last till the end of the line, and comments that start with &quot;/*&quot;, and end with &quot;*/&quot;. If &quot;{-keep}&quot; is used, only $1 will be set, and set to the entire comment. See &lt;http://msdn.microsoft.com/library/default.asp?url=/library/en-us/csspec/html/vclrfcsharpspec_C.asp&gt;.</dd> 
<dt>Caml</dt> 
<dd>Comments in <i>Caml</i> start with &quot;(*&quot;, end with &quot;*)&quot;, and can be nested. See &lt;http://www.cs.caltech.edu/courses/cs134/cs134b/book.pdf&gt; and &lt;http://pauillac.inria.fr/caml/index-eng.html&gt;.</dd> 
<dt>Cg</dt> 
<dd>The <i>Cg</i> language has two forms of comments. Comments that start with &quot;//&quot; and last till the end of the line, and comments that start with &quot;/*&quot;, and end with &quot;*/&quot;. If &quot;{-keep}&quot; is used, only $1 will be set, and set to the entire comment. See &lt;http://developer.nvidia.com/attach/3722&gt;.</dd> 
<dt>CLU</dt> 
<dd>In &quot;CLU&quot;, a comment starts with a procent sign (&quot;%&quot;), and ends with the next newline. See &lt;ftp://ftp.lcs.mit.edu:/pub/pclu/CLU-syntax.ps&gt; and &lt;http://www.pmg.lcs.mit.edu/CLU.html&gt;.</dd> 
<dt>COBOL</dt> 
<dd>Traditionally, comments in <i>COBOL</i> are indicated by an asteriks in the seventh column. This is what the pattern matches. Modern compiler may more lenient though. See &lt;http://www.csis.ul.ie/cobol/Course/COBOLIntro.htm&gt;, and &lt;http://www.csis.ul.ie/cobol/default.htm&gt;.</dd> 
<dt>CQL</dt> 
<dd>Comments in the chess query language (<i>CQL</i>) start with a semi colon (&quot;;&quot;) and last till the end of the line. See &lt;http://www.rbnn.com/cql/&gt;.</dd> 
<dt>Crystal Report</dt> 
<dd>The formula editor in <i>Crystal Reports</i> uses comments that start with &quot;//&quot;, and end with the end of the line.</dd> 
<dt>Dylan</dt> 
<dd>There are two types of comments in <i>Dylan</i>. They either start with &quot;//&quot;, or are nested comments, delimited with &quot;/*&quot; and &quot;*/&quot;. Under &quot;{-keep}&quot;, only $1 will be set, returning the entire comment. This pattern requires <i>perl 5.6.0</i> or newer.</dd> 
<dt>ECMAScript</dt> 
<dd>The <i>ECMAScript</i> language has two forms of comments. Comments that start with &quot;//&quot; and last till the end of the line, and comments that start with &quot;/*&quot;, and end with &quot;*/&quot;. If &quot;{-keep}&quot; is used, only $1 will be set, and set to the entire comment. <i>JavaScript</i> is Netscapes implementation of <i>ECMAScript</i>. See &lt;http://www.ecma-international.org/publications/files/ecma-st/Ecma-262.pdf&gt;, and &lt;http://www.ecma-international.org/publications/standards/Ecma-262.htm&gt;.</dd> 
<dt>Eiffel</dt> 
<dd><i>Eiffel</i> comments start with &quot;--&quot;, and last till the end of the line.</dd> 
<dt>False</dt> 
<dd>In <i>False</i>, comments start with &quot;{&quot; and end with &quot;}&quot;. See &lt;http://wouter.fov120.com/false/false.txt&gt;</dd> 
<dt>FPL</dt> 
<dd>The <i>FPL</i> language has two forms of comments. Comments that start with &quot;//&quot; and last till the end of the line, and comments that start with &quot;/*&quot;, and end with &quot;*/&quot;. If &quot;{-keep}&quot; is used, only $1 will be set, and set to the entire comment.</dd> 
<dt>Forth</dt> 
<dd>Comments in Forth start with &quot;\&quot;, and end with the end of the line. See also &lt;http://docs.sun.com/sb/doc/806-1377-10&gt;.</dd> 
<dt>Fortran</dt> 
<dd>There are two forms of <i>Fortran</i>. There's free form <i>Fortran</i>, which has comments that start with &quot;!&quot;, and end at the end of the line. The pattern for this is given by $RE{Fortran}. Fixed form <i>Fortran</i>, which has been obsoleted, has comments that start with &quot;C&quot;, &quot;c&quot; or &quot;*&quot; in the first column, or with &quot;!&quot; anywhere, but the sixth column. The pattern for this are given by &quot;$RE{Fortran}{fixed}&quot;. <p>See also &lt;http://www.cray.com/craydoc/manuals/007-3692-005/html-007-3692-005/&gt;.</p> </dd> 
<dt>Funge-98</dt> 
<dd>The esotoric language <i>Funge-98</i> uses comments that start and end with a &quot;;&quot;.</dd> 
<dt>fvwm2</dt> 
<dd>Configuration files for <i>fvwm2</i> have comments starting with a &quot;#&quot; and lasting the rest of the line.</dd> 
<dt>Haifu</dt> 
<dd><i>Haifu</i>, an esotoric language using haikus, has comments starting and ending with a &quot;,&quot;. See &lt;http://www.dangermouse.net/esoteric/haifu.html&gt;.</dd> 
<dt>Haskell</dt> 
<dd>There are two types of comments in <i>Haskell</i>. They either start with at least two dashes, or are nested comments, delimited with &quot;{-&quot; and &quot;-}&quot;. Under &quot;{-keep}&quot;, only $1 will be set, returning the entire comment. This pattern requires <i>perl 5.6.0</i> or newer.</dd> 
<dt>HTML</dt> 
<dd>In <i>HTML</i>, comments only appear inside a <i>comment declaration</i>. A comment declaration starts with a &quot;&lt;!&quot;, and ends with a &quot;&gt;&quot;. Inside this declaration, we have zero or more comments. Comments starts with &quot;--&quot; and end with &quot;--&quot;, and are optionally followed by whitespace. The pattern &quot;$RE{comment}{HTML}&quot; recognizes those comment declarations (and hence more than a comment). Note that this is not the same as something that starts with &quot;&lt;!--&quot; and ends with &quot;--&gt;&quot;, because the following will be matched completely:  <pre>    &lt;!--  First  Comment   --
      --&gt; Second Comment &lt;!--
      --  Third  Comment   --&gt;
    </pre> <p>Do not be fooled by what your favourite browser thinks is an HTML comment.</p> <p>If &quot;{-keep}&quot; is used, the following are returned:</p> </dd>
</dl> <dl> 
<dt>$1</dt> 
<dd>captures the entire comment declaration.</dd> 
<dt>$2</dt> 
<dd>captures the MDO (markup declaration open), &quot;&lt;!&quot;.</dd> 
<dt>$3</dt> 
<dd>captures the content between the MDO and the MDC.</dd> 
<dt>$4</dt> 
<dd>captures the (last) comment, without the surrounding dashes.</dd> 
<dt>$5</dt> 
<dd>captures the MDC (markup declaration close), &quot;&gt;&quot;.</dd>
</dl> 
<dl> 
<dt>Hugo</dt> 
<dd>There are two types of comments in <i>Hugo</i>. They either start with &quot;!&quot; (which cannot be followed by a &quot;\&quot;), or are nested comments, delimited with &quot;!\&quot; and &quot;\!&quot;. Under &quot;{-keep}&quot;, only $1 will be set, returning the entire comment. This pattern requires <i>perl 5.6.0</i> or newer.</dd> 
<dt>Icon</dt> 
<dd><i>Icon</i> has comments that start with &quot;#&quot; and end at the next new line. See &lt;http://www.toolsofcomputing.com/IconHandbook/IconHandbook.pdf&gt;, &lt;http://www.cs.arizona.edu/icon/index.htm&gt;, and &lt;http://burks.bton.ac.uk/burks/language/icon/index.htm&gt;.</dd> 
<dt>ILLGOL</dt> 
<dd>The esotoric language <i>ILLGOL</i> uses comments starting with <i>NB</i> and lasting till the end of the line. See &lt;http://www.catseye.mb.ca/esoteric/illgol/index.html&gt;.</dd> 
<dt>INTERCAL</dt> 
<dd>Comments in INTERCAL are single line comments. They start with one of the keywords &quot;NOT&quot; or &quot;N'T&quot;, and can optionally be preceded by the keywords &quot;DO&quot; and &quot;PLEASE&quot;. If both keywords are used, &quot;PLEASE&quot; precedes &quot;DO&quot;. Keywords are separated by whitespace.</dd> 
<dt>J</dt> 
<dd>The language <i>J</i> uses comments that start with &quot;NB.&quot;, and that last till the end of the line. See &lt;http://www.jsoftware.com/books/help/primer/contents.htm&gt;, and &lt;http://www.jsoftware.com/&gt;.</dd> 
<dt>Java</dt> 
<dd>The <i>Java</i> language has two forms of comments. Comments that start with &quot;//&quot; and last till the end of the line, and comments that start with &quot;/*&quot;, and end with &quot;*/&quot;. If &quot;{-keep}&quot; is used, only $1 will be set, and set to the entire comment.</dd> 
<dt>JavaDoc</dt> 
<dd>The <i>Javadoc</i> documentation syntax is demarked with a subset of ordinary Java comments to separate it from code. Comments start with &quot;/**&quot; end with &quot;*/&quot;. If &quot;{-keep}&quot; is used, only $1 will be set, and set to the entire comment. See &lt;http://www.oracle.com/technetwork/java/javase/documentation/index-137868.html#format&gt;.</dd> 
<dt>JavaScript</dt> 
<dd>The <i>JavaScript</i> language has two forms of comments. Comments that start with &quot;//&quot; and last till the end of the line, and comments that start with &quot;/*&quot;, and end with &quot;*/&quot;. If &quot;{-keep}&quot; is used, only $1 will be set, and set to the entire comment. <i>JavaScript</i> is Netscapes implementation of <i>ECMAScript</i>. See &lt;http://www.mozilla.org/js/language/E262-3.pdf&gt;, and &lt;http://www.mozilla.org/js/language/&gt;.</dd> 
<dt>LaTeX</dt> 
<dd>The documentation language <i>LaTeX</i> uses comments starting with &quot;%&quot; and ending at the end of the line.</dd> 
<dt>Lisp</dt> 
<dd>Comments in <i>Lisp</i> start with a semi-colon (&quot;;&quot;) and last till the end of the line.</dd> 
<dt>LPC</dt> 
<dd>The <i>LPC</i> language has comments starting with &quot;/*&quot; and ending with &quot;*/&quot;.</dd> 
<dt>LOGO</dt> 
<dd>Comments for the language <i>LOGO</i> start with &quot;;&quot;, and last till the end of the line.</dd> 
<dt>lua</dt> 
<dd>Comments for the <i>lua</i> language start with &quot;--&quot;, and last till the end of the line. See also &lt;http://www.lua.org/manual/manual.html&gt;.</dd> 
<dt>M, MUMPS</dt> 
<dd>In &quot;M&quot; (aka &quot;MUMPS&quot;), comments start with a semi-colon, and last till the end of a line. The language specification requires the semi-colon to be preceded by one or more <i>linestart character</i>s. Those characters default to a space, but that's configurable. This requirement, of preceding the comment with linestart characters is <b>not</b> tested for. See &lt;ftp://ftp.intersys.com/pub/openm/ism/ism64docs.zip&gt;, &lt;http://mtechnology.intersys.com/mproducts/openm/index.html&gt;, and &lt;http://mcenter.com/mtrc/index.html&gt;.</dd> 
<dt>m4</dt> 
<dd>By default, the preprocessor language <i>m4</i> uses single line comments, that start with a &quot;#&quot; and continue to the end of the line, including the newline. The pattern &quot;$RE {comment} {m4}&quot; matches such comments. In <i>m4</i>, it is possible to change the starting token though. See &lt;http://wolfram.schneider.org/bsd/7thEdManVol2/m4/m4.pdf&gt;, &lt;http://www.cs.stir.ac.uk/~kjt/research/pdf/expl-m4.pdf&gt;, and &lt;http://www.gnu.org/software/m4/manual/&gt;.</dd> 
<dt>Modula-2</dt> 
<dd>In &quot;Modula-2&quot;, comments start with &quot;(*&quot;, and end with &quot;*)&quot;. Comments may be nested. See &lt;http://www.modula2.org/&gt;.</dd> 
<dt>Modula-3</dt> 
<dd>In &quot;Modula-3&quot;, comments start with &quot;(*&quot;, and end with &quot;*)&quot;. Comments may be nested. See &lt;http://www.m3.org/&gt;.</dd> 
<dt>mutt</dt> 
<dd>Configuration files for <i>mutt</i> have comments starting with a &quot;#&quot; and lasting the rest of the line.</dd> 
<dt>Nickle</dt> 
<dd>The <i>Nickle</i> language has one line comments starting with &quot;#&quot; (like Perl), or multiline comments delimited by &quot;/*&quot; and &quot;*/&quot; (like C). Under &quot;-keep&quot;, only $1 will be set. See also &lt;http://www.nickle.org&gt;.</dd> 
<dt>Oberon</dt> 
<dd>Comments in <i>Oberon</i> start with &quot;(*&quot; and end with &quot;*)&quot;. See &lt;http://www.oberon.ethz.ch/oreport.html&gt;.</dd> 
<dt>Pascal</dt> 
<dd>There are many implementations of Pascal. This modules provides pattern for comments of several implementations.</dd>
</dl> <dl> 
<dt>&quot;$RE{comment}{Pascal}&quot;</dt> 
<dd>This is the pattern that recognizes comments according to the Pascal ISO standard. This standard says that comments start with either &quot;{&quot;, or &quot;(*&quot;, and end with &quot;}&quot; or &quot;*)&quot;. This means that &quot;{*)&quot; and &quot;(*}&quot; are considered to be comments. Many Pascal applications don't allow this. See &lt;http://www.pascal-central.com/docs/iso10206.txt&gt;</dd> 
<dt>&quot;$RE{comment}{Pascal}{Alice}&quot;</dt> 
<dd>The <i>Alice Pascal</i> compiler accepts comments that start with &quot;{&quot; and end with &quot;}&quot;. Comments are not allowed to contain newlines. See &lt;http://www.templetons.com/brad/alice/language/&gt;.</dd> 
<dt>&quot;$RE{comment}{Pascal}{Delphi}&quot;, &quot;$RE{comment}{Pascal}{Free}&quot; and &quot;$RE{comment}{Pascal}{GPC}&quot;</dt> 
<dd>The <i>Delphi Pascal</i>, <i>Free Pascal</i> and the <i>Gnu Pascal Compiler</i> implementations of Pascal all have comments that either start with &quot;//&quot; and last till the end of the line, are delimited with &quot;{&quot; and &quot;}&quot; or are delimited with &quot;(*&quot; and &quot;*)&quot;. Patterns for those comments are given by &quot;$RE{comment}{Pascal}{Delphi}&quot;, &quot;$RE{comment}{Pascal}{Free}&quot; and &quot;$RE{comment}{Pascal}{GPC}&quot; respectively. These patterns only set $1 when &quot;{-keep}&quot; is used, which will then include the entire comment. <p>See &lt;http://info.borland.com/techpubs/delphi5/oplg/&gt;, &lt;http://www.freepascal.org/docs-html/ref/ref.html&gt; and &lt;http://www.gnu-pascal.de/gpc/&gt;.</p> </dd> 
<dt>&quot;$RE{comment}{Pascal}{Workshop}&quot;</dt> 
<dd>The <i>Workshop Pascal</i> compiler, from SUN Microsystems, allows comments that are delimited with either &quot;{&quot; and &quot;}&quot;, delimited with &quot;(*)&quot; and &quot;*&quot;), delimited with &quot;/*&quot;, and &quot;*/&quot;, or starting and ending with a double quote (&quot;&quot;&quot;). When &quot;{-keep}&quot; is used, only $1 is set, and returns the entire comment. <p>See &lt;http://docs.sun.com/db/doc/802-5762&gt;.</p> </dd>
</dl> 
<dl> 
<dt>PEARL</dt> 
<dd>Comments in <i>PEARL</i> start with a &quot;!&quot; and last till the end of the line, or start with &quot;/*&quot; and end with &quot;*/&quot;. With &quot;{-keep}&quot;, $1 will be set to the entire comment.</dd> 
<dt>PHP</dt> 
<dd>Comments in <i>PHP</i> start with either &quot;#&quot; or &quot;//&quot; and last till the end of the line, or are delimited by &quot;/*&quot; and &quot;*/&quot;. With &quot;{-keep}&quot;, $1 will be set to the entire comment.</dd> 
<dt>PL/B</dt> 
<dd>In <i>PL/B</i>, comments start with either &quot;.&quot; or &quot;;&quot;, and end with the next newline. See &lt;http://www.mmcctech.com/pl-b/plb-0010.htm&gt;.</dd> 
<dt>PL/I</dt> 
<dd>The <i>PL/I</i> language has comments starting with &quot;/*&quot; and ending with &quot;*/&quot;.</dd> 
<dt>PL/SQL</dt> 
<dd>In <i>PL/SQL</i>, comments either start with &quot;--&quot; and run till the end of the line, or start with &quot;/*&quot; and end with &quot;*/&quot;.</dd> 
<dt>Perl</dt> 
<dd><i>Perl</i> uses comments that start with a &quot;#&quot;, and continue till the end of the line.</dd> 
<dt>Portia</dt> 
<dd>The <i>Portia</i> programming language has comments that start with &quot;//&quot;, and last till the end of the line.</dd> 
<dt>Python</dt> 
<dd><i>Python</i> uses comments that start with a &quot;#&quot;, and continue till the end of the line.</dd> 
<dt>Q-BAL</dt> 
<dd>Comments in the <i>Q-BAL</i> language start with &quot;`&quot; (a backtick), and contine till the end of the line.</dd> 
<dt>QML</dt> 
<dd>In &quot;QML&quot;, comments start with &quot;#&quot; and last till the end of the line. See &lt;http://www.questionmark.com/uk/qml/overview.doc&gt;.</dd> 
<dt>R</dt> 
<dd>The statistical language <i>R</i> uses comments that start with a &quot;#&quot; and end with the following new line. See &lt;http://www.r-project.org/&gt;.</dd> 
<dt>REBOL</dt> 
<dd>Comments for the <i>REBOL</i> language start with &quot;;&quot; and last till the end of the line.</dd> 
<dt>Ruby</dt> 
<dd>Comments in <i>Ruby</i> start with &quot;#&quot; and last till the end of the time.</dd> 
<dt>Scheme</dt> 
<dd><i>Scheme</i> comments start with &quot;;&quot;, and last till the end of the line. See &lt;http://schemers.org/&gt;.</dd> 
<dt>shell</dt> 
<dd>Comments in various <i>shell</i>s start with a &quot;#&quot; and end at the end of the line.</dd> 
<dt>Shelta</dt> 
<dd>The esotoric language <i>Shelta</i> uses comments that start and end with a &quot;;&quot;. See &lt;http://www.catseye.mb.ca/esoteric/shelta/index.html&gt;.</dd> 
<dt>SLIDE</dt> 
<dd>The <i>SLIDE</i> language has two froms of comments. First there is the line comment, which starts with a &quot;#&quot; and includes the rest of the line (just like Perl). Second, there is the multiline, nested comment, which are delimited by &quot;(*&quot; and &quot;*)&quot;. Under C{-keep}&gt;, only $1 is set, and is set to the entire comment. See &lt;http://www.cs.freedom.nlrkeley.edu/~ug/slide/docs/slide/spec/spec_frame_intro.shtml&gt;.</dd> 
<dt>slrn</dt> 
<dd>Configuration files for <i>slrn</i> have comments starting with a &quot;%&quot; and lasting the rest of the line.</dd> 
<dt>Smalltalk</dt> 
<dd><i>Smalltalk</i> uses comments that start and end with a double quote, &quot;&quot;&quot;.</dd> 
<dt>SMITH</dt> 
<dd>Comments in the <i>SMITH</i> language start with &quot;;&quot;, and last till the end of the line.</dd> 
<dt>Squeak</dt> 
<dd>In the Smalltalk variant <i>Squeak</i>, comments start and end with &quot;&quot;&quot;. Double quotes can appear inside comments by doubling them.</dd> 
<dt>SQL</dt> 
<dd>Standard <i>SQL</i> uses comments starting with two or more dashes, and ending at the end of the line. <p><i>MySQL</i> does not follow the standard. Instead, it allows comments that start with a &quot;#&quot; or &quot;-- &quot; (that's two dashes and a space) ending with the following newline, and comments starting with &quot;/*&quot;, and ending with the next &quot;;&quot; or &quot;*/&quot; that isn't inside single or double quotes. A pattern for this is returned by &quot;$RE{comment}{SQL}{MySQL}&quot;. With &quot;{-keep}&quot;, only $1 will be set, and it returns the entire comment.</p> </dd> 
<dt>Tcl</dt> 
<dd>In <i>Tcl</i>, comments start with &quot;#&quot; and continue till the end of the line.</dd> 
<dt>TeX</dt> 
<dd>The documentation language <i>TeX</i> uses comments starting with &quot;%&quot; and ending at the end of the line.</dd> 
<dt>troff</dt> 
<dd>The document formatting language <i>troff</i> uses comments starting with &quot;\&quot;&quot;, and continuing till the end of the line.</dd> 
<dt>Ubercode</dt> 
<dd>The Windows programming language <i>Ubercode</i> uses comments that start with &quot;//&quot; and continue to the end of the line. See &lt;http://www.ubercode.com&gt;.</dd> 
<dt>vi</dt> 
<dd>In configuration files for the editor <i>vi</i>, one can use comments starting with &quot;&quot;&quot;, and ending at the end of the line.</dd> 
<dt>*W</dt> 
<dd>In the language <i>*W</i>, comments start with &quot;||&quot;, and end with &quot;!!&quot;.</dd> 
<dt>zonefile</dt> 
<dd>Comments in DNS <i>zonefile</i>s start with &quot;;&quot;, and continue till the end of the line.</dd> 
<dt>ZZT-OOP</dt> 
<dd>The in-game language <i>ZZT-OOP</i> uses comments that start with a &quot;'&quot; character, and end at the following newline. See &lt;http://dave2.rocketjump.org/rad/zzthelp/lang.html&gt;.</dd>
</dl> <h2>REFERENCES</h2>
<dl> 
<dt><b>[Go 90]</b></dt> 
<dd>Charles F. Goldfarb: <i>The SGML Handbook</i>. Oxford: Oxford University Press. <b>1990</b>. ISBN 0-19-853737-9. Ch. 10.3, pp 390-391.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Regexp::Common for a general description of how to use this interface.</p> <h2>AUTHOR</h2>
<p>Damian Conway (damian@conway.org)</p> <h2>MAINTENANCE</h2>
<p>This package is maintained by Abigail (<i>regexp-common@abigail.freedom.nl</i>).</p> <h2>BUGS AND IRRITATIONS</h2>
<p>Bound to be plenty.</p>
<p>For a start, there are many common regexes missing. Send them in to <i>regexp-common@abigail.freedom.nl</i>.</p> <h2>LICENSE and COPYRIGHT</h2>
<p>This software is Copyright (c) 2001 - 2024, Damian Conway and Abigail.</p>
<p>This module is free software, and maybe used under any of the following licenses:</p>

<pre> 1) The Perl Artistic License.     See the file COPYRIGHT.AL.
 2) The Perl Artistic License 2.0. See the file COPYRIGHT.AL2.
 3) The BSD License.               See the file COPYRIGHT.BSD.
 4) The MIT License.               See the file COPYRIGHT.MIT.
</pre>
