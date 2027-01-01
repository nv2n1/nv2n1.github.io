---

title: "perlsh(1)"
name: "perlsh"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perlsh/"
description: "perlsh – one-line perl evaluator with line editing function and variable name completion function"
---

<p>perlsh – one-line perl evaluator with line editing function and <br/> variable name completion function</p> <h2>SYNOPSIS</h2>
<pre><code>  perlsh</code></pre><h2>DESCRIPTION</h2>
<p>This program reads input a line, and evaluates it by perl interpreter, and prints the result. If the result is a list value then each value of the list is printed line by line. This program can be used as a very strong calculator which has whole perl functions.</p>
<p>This is a sample program Term::ReadLine::Gnu module. When you input a line, the line editing function of GNU Readline Library is available. Perl symbol name completion function is also available.</p>
<p>Before invoking, this program reads <i>~/.perlshrc</i> and evaluates the content of the file.</p>
<p>When this program is terminated, the content of the history buffer is saved in a file <i>~/.perlsh_history</i>, and it is read at next invoking.</p> <h2>VARIABLES</h2>
<p>You can customize the behavior of &quot;perlsh&quot; by setting following variables in <i>~/.perlshrc</i>;</p>
<dl> 
<dt>$PerlSh::PS1</dt> 
<dd>The primary prompt string. The following backslash-escaped special characters can be used.  <pre>        \h: host name
        \u: user name
        \w: package name
        \!: history number
    </pre> <p>The default value is `&quot;\w[\!]$ &quot;'.</p> </dd> 
<dt>$PerlSh::PS2</dt> 
<dd>The secondary prompt string. The default value is `&quot;&gt; &quot;'.</dd> 
<dt>$PerlSh::HISTFILE</dt> 
<dd>The name of the file to which the command history is saved. The default value is &quot;~/.perlsh_history&quot;.</dd> 
<dt>$PerlSh::HISTSIZE</dt> 
<dd>If not &quot;undef&quot;, this is the maximum number of commands to remember in the history. The default value is 256.</dd> 
<dt>$PerlSh::STRICT</dt> 
<dd>If true, restrict unsafe constructs. See &quot;use strict&quot; in perl man page. The default value is 0;</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>~/.perlshrc</i></dt> 
<dd>This file is eval-ed at initialization. If a subroutine &quot;afterinit&quot; is defined in this file, it will be eval-ed after initialization. Here is a sample.  <pre>        # -*- mode: perl -*-
        # decimal to hexa
        sub h { map { sprintf(&quot;0x%x&quot;, $_ ) } @_;}
        sub tk {
            $t-&gt;tkRunning(1);
            use Tk;
            $mw = MainWindow-&gt;new();
        }
        # for debugging Term::ReadLine::Gnu
        sub afterinit {
            *t = \$PerlSh::term;
            *a = \$PerlSh::attribs;
        }
    </pre> </dd> 
<dt><i>~/.perlsh_history</i></dt> 
 
<dt><i>~/.inputrc</i></dt> 
<dd>A initialization file for the GNU Readline Library. Refer its manual for details.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Term::ReadLine::Gnu &lt;http://search.cpan.org/dist/Term-ReadLine-Gnu/&gt;</p>
<p>GNU Readline Library &lt;https://tiswww.cwru.edu/php/chet/readline/rltop.html&gt;</p> <h2>AUTHOR</h2>
<p>Hiroo Hayashi &lt;hiroo.hayashi@computer.org&gt;</p>
