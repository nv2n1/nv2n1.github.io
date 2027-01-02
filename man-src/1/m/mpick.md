---
title: "mpick(1)"
name: "mpick"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mpick/"
description: "mpick – advanced message filter"
---

<p><code>mpick</code> – advanced message filter</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>mpick</code></td> <td>[<code>-F</code> <var>file</var>] [<code>-T</code>] [<code>-v</code>] [<code>-t</code> <var>test</var>] [<var>msgs ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>mpick</code> prints all matching messages.</p>
<p>If used interactively, <code>mpick</code> will default to the current sequence. Otherwise, <code>mpick</code> will read filenames from the standard input.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-F</code> <var>file</var></dt> 
<dd>Read expression from <var>file</var> and only show matching messages, see TESTS. <var>file</var>,</dd> 
<dt><code>-T</code></dt> 
<dd>Include whole thread.</dd> 
<dt><code>-t</code> <var>test</var></dt> 
<dd>Only show messages matching the expression <var>test</var>, see TESTS.</dd> 
<dt><code>-v</code></dt> 
<dd>Print how many messages were tested and picked to standard error.</dd>
</dl> <h2>TESTS</h2>
<p><code>mpick</code> tests are given by the following EBNF:</p> <pre>&lt;expr&gt;     ::= &lt;expr&gt; ? &lt;expr&gt; : &lt;expr&gt;  -- ternary operator
             | &lt;expr&gt; || &lt;expr&gt;  -- disjunction
             | &lt;expr&gt; &amp;&amp; &lt;expr&gt;  -- conjunction
             | ! &lt;expr&gt;          -- negation
             | ( &lt;expr&gt; )
             | &lt;expr&gt; &quot;|&quot;  &lt;str&gt; -- pipe current mail to command
             | &lt;expr&gt; &quot;&gt;&gt;&quot; &lt;str&gt; -- append current mail to file
             | &lt;expr&gt; &quot;&gt;&quot;  &lt;str&gt; -- write current mail to file
             | &lt;flagprop&gt;
             | &lt;timeprop&gt; &lt;numop&gt; &lt;dur&gt;
             | &lt;numprop&gt; &lt;numop&gt; &lt;num&gt;
             | &lt;hdrprop&gt; &lt;decodeop&gt; &lt;strop&gt; &lt;str&gt;
             | &lt;strprop&gt; &lt;strop&gt; &lt;str&gt;
             | prune             -- do not match further messages in thread
             | print             -- always true value
             | skip              -- always false value
             | &lt;let&gt;
             | &lt;ident&gt;

&lt;flagprop&gt; ::= child | draft | flagged | info | new | parent | passed
             | replied  | seen | selected | trashed

&lt;timeprop&gt; ::= atime | ctime | mtime | date

&lt;numprop&gt;  ::= depth | kept | replies | index | size | total

&lt;numop&gt;    ::= &lt;= | &lt; | &gt;= | &gt; | == | = | !=

&lt;dur&gt;      ::= &quot;./path&quot;          -- mtime of relative path
             | &quot;/path&quot;           -- mtime of absolute path
             | &quot;YYYY-MM-DD HH:MM:SS&quot;
             | &quot;YYYY-MM-DD&quot;      -- at midnight
             | &quot;HH:MM:SS&quot;        -- today
             | &quot;HH:MM&quot;           -- today
             | &quot;-[0-9]+d&quot;        -- n days ago at midnight
             | &quot;-[0-9]+h&quot;        -- n hours before now
             | &quot;-[0-9]+m&quot;        -- n minutes before now
             | &quot;-[0-9]+s&quot;        -- n seconds before now
             | [0-9]+            -- absolute epoch time

&lt;num&gt;      ::= [0-9]+ ( c        -- *1
                      | b        -- *512
                      | k        -- *1024
                      | M        -- *1024*1024
                      | G        -- *1024*1024*1024
                      | T )?     -- *1024*1024*1024*1024
             | cur               -- index of cur message

&lt;hdrprop&gt;  ::= from | to | subject | &lt;str&gt;

&lt;decodeop&gt; ::= . addr          -- match address parts
             | . disp          -- match address display parts
             |                 -- empty matches raw headers

&lt;strprop&gt;  ::= path

&lt;strop&gt;    ::= == | = | !=       -- string (in)equality
             | ===    | !===     -- case insensitive string (in)equality
             | ~~     | !~~      -- glob (fnmatch)
             | ~~~    | !~~~     -- case insensitive glob (fnmatch)
             | =~     | !=~ | !~ -- POSIX Extended Regular Expressions
             | =~~    | !=~~     -- case insensitive POSIX Extended Regular Expressions

&lt;str&gt;      ::= &quot; ([^&quot;] | &quot;&quot;)+ &quot;  -- use &quot;&quot; for a single &quot; inside &quot;
             | $[A-Za-z0-9_]+    -- environment variable

-- let expressions evaluate the expression following the `in` keyword,
-- the bindings are lazily evaluated.
&lt;let&gt;      ::= { let &lt;ident&gt; = &lt;scope&gt; } in &lt;scope&gt;

-- Inside the scope previously defined idents are replaced with expressions
&lt;scope&gt;    ::= &lt;expr&gt;

&lt;ident&gt;    ::= [A-Za-z_][A-Za-z0-9_]+</pre> <h2>EXIT STATUS</h2>
<p>The <code>mpick</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>EXAMPLES</h2>
<p>You can pick mails to move them into another <code>maildir</code>.</p>

<p><code>mv $(mlist ./INBOX | mpick -t 'from =~ &quot;@github&quot;') ./github/cur</code></p>
<p>Or you can use <code>mpick</code> to pick mails from the current sequence.</p>

<p><code>mpick -t 'subject =~~ &quot;mblaze&quot;' | mscan</code></p>
<p>A more advanced <code>mpick</code> expression to pick mails in a certain time span, which are flagged as replied or not seen.</p> <pre>mpick -t 'date &gt;= &quot;2016-01-01&quot; &amp;&amp; date &lt; &quot;2017-01-01&quot; &amp;&amp; (replied || !seen)'</pre> <p>And to find other mblaze users.</p>

<p><code>mpick -t '&quot;User-Agent&quot; =~~ &quot;mblaze&quot;' | mscan</code></p> <h2>SEE ALSO</h2>
<p>lr(1), <a href="/docs/linux/man/1-mailx/">mailx</a>(1)</p> <h2>AUTHORS</h2>
<p>Leah Neukirchen &lt;<a href="mailto:leah@vuxu.org">leah@vuxu.org</a>&gt; <br/> Duncan Overbruck &lt;<a href="mailto:mail@duncano.de">mail@duncano.de</a>&gt;</p> <h2>LICENSE</h2>
<p><code>mpick</code> is in the public domain.</p>
<p>To the extent possible under law, the creator of this work has waived all copyright and related or neighboring rights to this work.</p>
<p><a href="http://creativecommons.org/publicdomain/zero/1.0/">http://creativecommons.org/publicdomain/zero/1.0/</a></p>
