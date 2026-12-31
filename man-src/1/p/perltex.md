---

title: "perltex(1)"
name: "perltex"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perltex/"
description: "perltex – enable LaTeX macros to be defined in terms of Perl code"
---

<p>perltex – enable LaTeX macros to be defined in terms of Perl code</p> <h2>SYNOPSIS</h2>
<pre><code>perltex [--help] [--latex=program] [--[no]safe] [--permit=feature] [--makesty] [latex options]</code></pre><h2>DESCRIPTION</h2>
<p>LaTeX -- through the underlying TeX typesetting system -- produces beautifully typeset documents but has a macro language that is difficult to program. In particular, support for complex string manipulation is largely lacking. Perl is a popular general-purpose programming language whose forte is string manipulation. However, it has no typesetting capabilities whatsoever.</p>
<p>Clearly, Perl's programmability could complement LaTeX's typesetting strengths. <b>perltex</b> is the tool that enables a symbiosis between the two systems. All a user needs to do is compile a LaTeX document using <b>perltex</b> instead of <b>latex</b>. (<b>perltex</b> is actually a wrapper for <b>latex</b>, so no <b>latex</b> functionality is lost.) If the document includes a &quot;\usepackage{perltex}&quot; in its preamble, then &quot;\perlnewcommand&quot; and &quot;\perlrenewcommand&quot; macros will be made available. These behave just like LaTeX's &quot;\newcommand&quot; and &quot;\renewcommand&quot; except that the macro body contains Perl code instead of LaTeX code.</p> <h2>OPTIONS</h2>
<p><b>perltex</b> accepts the following command-line options:</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display basic usage information.</dd> 
<dt><b>--latex</b>=<i>program</i></dt> 
<dd>Specify a program to use instead of <b>latex</b>. For example, &quot;--latex=pdflatex&quot; would typeset the given document using <b>pdflatex</b> instead of ordinary <b>latex</b>.</dd> 
<dt><b>--</b>[<b>no</b>]<b>safe</b></dt> 
<dd>Enable or disable sandboxing. With the default of <b>--safe</b>, <b>perltex</b> executes the code from a &quot;\perlnewcommand&quot; or &quot;\perlrenewcommand&quot; macro within a protected environment that prohibits ``unsafe'' operations such as accessing files or executing external programs. Specifying <b>--nosafe</b> gives the LaTeX document <i>carte blanche</i> to execute any arbitrary Perl code, including that which can harm the user's files. See Safe for more information.</dd> 
<dt><b>--permit</b>=<i>feature</i></dt> 
<dd>Permit particular Perl operations to be performed. The <b>--permit</b> option, which can be specified more than once on the command line, enables finer-grained control over the <b>perltex</b> sandbox. See Opcode for more information.</dd> 
<dt><b>--makesty</b></dt> 
<dd>Generate a LaTeX style file called <i>noperltex.sty</i>. Replacing the document's &quot;\usepackage{perltex}&quot; line with &quot;\usepackage{noperltex}&quot; produces the same output but does not require PerlTeX, making the document suitable for distribution to people who do not have PerlTeX installed. The disadvantage is that <i>noperltex.sty</i> is specific to the document that produced it. Any changes to the document's PerlTeX macro definitions or macro invocations necessitates rerunning <b>perltex</b> with the <b>--makesty</b> option.</dd>
</dl>
<p>These options are then followed by whatever options are normally passed to <b>latex</b> (or whatever program was specified with &quot;--latex&quot;), including, for instance, the name of the <i>.tex</i> file to compile.</p> <h2>EXAMPLES</h2>
<p>In its simplest form, <b>perltex</b> is run just like <b>latex</b>:</p>

<pre>    perltex myfile.tex
</pre>
<p>To use <b>pdflatex</b> instead of regular <b>latex</b>, use the <b>--latex</b> option:</p>

<pre>    perltex --latex=pdflatex myfile.tex
</pre>
<p>If LaTeX gives a ``&quot;trapped by operation mask&quot;'' error and you trust the <i>.tex</i> file you're trying to compile not to execute malicious Perl code (e.g., because you wrote it yourself), you can disable <b>perltex</b>'s safety mechansisms with <b>--nosafe</b>:</p>

<pre>    perltex --nosafe myfile.tex
</pre>
<p>The following command gives documents only <b>perltex</b>'s default permissions (&quot;:browse&quot;) plus the ability to open files and invoke the &quot;time&quot; command:</p>

<pre>    perltex --permit=:browse --permit=:filesys_open
      --permit=time myfile.tex
</pre> <h2>ENVIRONMENT</h2>
<p><b>perltex</b> honors the following environment variables:</p>
<dl> 
<dt>PERLTEX</dt> 
<dd>Specify the filename of the LaTeX compiler. The LaTeX compiler defaults to ``&quot;latex&quot;''. The &quot;PERLTEX&quot; environment variable overrides this default, and the <b>--latex</b> command-line option (see &quot;OPTIONS&quot;) overrides that.</dd>
</dl> <h2>FILES</h2>
<p>While compiling <i>jobname.tex</i>, <b>perltex</b> makes use of the following files:</p>
<dl> 
<dt><i>jobname.lgpl</i></dt> 
<dd>log file written by Perl; helpful for debugging Perl macros</dd> 
<dt><i>jobname.topl</i></dt> 
<dd>information sent from LaTeX to Perl</dd> 
<dt><i>jobname.frpl</i></dt> 
<dd>information sent from Perl to LaTeX</dd> 
<dt><i>jobname.tfpl</i></dt> 
<dd>``flag'' file whose existence indicates that <i>jobname.topl</i> contains valid data</dd> 
<dt><i>jobname.ffpl</i></dt> 
<dd>``flag'' file whose existence indicates that <i>jobname.frpl</i> contains valid data</dd> 
<dt><i>jobname.dfpl</i></dt> 
<dd>``flag'' file whose existence indicates that <i>jobname.ffpl</i> has been deleted</dd> 
<dt><i>noperltex-#.tex</i></dt> 
<dd>file generated by <i>noperltex.sty</i> for each PerlTeX macro invocation</dd>
</dl> <h2>NOTES</h2>
<p><b>perltex</b>'s sandbox defaults to what Opcode calls ``&quot;:browse&quot;''.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-latex/">latex</a></b>(1), <b><a href="/docs/linux/man/1-pdflatex/">pdflatex</a></b>(1), <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b><a href="/docs/linux/man/3-safe/">Safe</a></b>(3pm), <b><a href="/docs/linux/man/3-opcode/">Opcode</a></b>(3pm)</p> <h2>AUTHOR</h2>
<p>Scott Pakin, <i>scott+pt@pakin.org</i></p>
