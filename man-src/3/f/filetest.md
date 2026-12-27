---
title: "filetest(3)"
name: "filetest"
section: "3"
letter: "f"
url: "/docs/linux/man/3-filetest/"
description: "filetest – Perl pragma to control the filetest permission operators"
---

<p>filetest – Perl pragma to control the filetest permission operators</p> <h2>SYNOPSIS</h2>
<pre><code>    $can_perhaps_read = -r "file";      # use the mode bits
    {
        use filetest 'access';          # intuit harder
        $can_really_read = -r "file";
    }
    $can_perhaps_read = -r "file";      # use the mode bits again</code></pre><h2>DESCRIPTION</h2>
<p>This pragma tells the compiler to change the behaviour of the filetest permission operators, &quot;-r&quot; &quot;-w&quot; &quot;-x&quot; &quot;-R&quot; &quot;-W&quot; &quot;-X&quot; (see perlfunc).</p>
<p>The default behaviour of file test operators is to use the simple mode bits as returned by the <b>stat()</b> family of system calls. However, many operating systems have additional features to define more complex access rights, for example ACLs (Access Control Lists). For such environments, &quot;use filetest&quot; may help the permission operators to return results more consistent with other tools.</p>
<p>The &quot;use filetest&quot; or &quot;no filetest&quot; statements affect file tests defined in their block, up to the end of the closest enclosing block (they are lexically block-scoped).</p>
<p>Currently, only the &quot;access&quot; sub-pragma is implemented. It enables (or disables) the use of <b>access()</b> when available, that is, on most UNIX systems and other POSIX environments. See details below.</p> <h3>Consider this carefully</h3>
<p>The <b>stat()</b> mode bits are probably right for most of the files and directories found on your system, because few people want to use the additional features offered by <b>access()</b>. But you may encounter surprises if your program runs on a system that uses ACLs, since the <b>stat()</b> information won't reflect the actual permissions.</p>
<p>There may be a slight performance decrease in the filetest operations when the filetest pragma is in effect, because checking bits is very cheap.</p>
<p>Also, note that using the file tests for security purposes is a lost cause from the start: there is a window open for race conditions (who is to say that the permissions will not change between the test and the real operation?). Therefore if you are serious about security, just try the real operation and test for its success - think in terms of atomic operations. Filetests are more useful for filesystem administrative tasks, when you have no need for the content of the elements on disk.</p> <h3>The &quot;access&quot; sub-pragma</h3>
<p>UNIX and POSIX systems provide an abstract <b>access()</b> operating system call, which should be used to query the read, write, and execute rights. This function hides various distinct approaches in additional operating system specific security features, like Access Control Lists (ACLs)</p>
<p>The extended filetest functionality is used by Perl only when the argument of the operators is a filename, not when it is a filehandle.</p> <h3>Limitation with regard to &quot;_&quot;</h3>
<p>Because <b>access()</b> does not invoke <b>stat()</b> (at least not in a way visible to Perl), <b>the stat result cache &quot;_&quot; is not set</b>. This means that the outcome of the following two tests is different. The first has the stat bits of <i>/etc/passwd</i> in &quot;_&quot;, and in the second case this still contains the bits of &quot;/etc&quot;.</p>

<pre> { -d '/etc';
   -w '/etc/passwd';
   print -f _ ? 'Yes' : 'No';   # Yes
 }
 { use filetest 'access';
   -d '/etc';
   -w '/etc/passwd';
   print -f _ ? 'Yes' : 'No';   # No
 }
</pre>
<p>Of course, unless your OS does not implement <b>access()</b>, in which case the pragma is simply ignored. Best not to use &quot;_&quot; at all in a file where the filetest pragma is active!</p>
<p>As a side effect, as &quot;_&quot; doesn't work, stacked filetest operators (&quot;-f -w $file&quot;) won't work either.</p>
<p>This limitation might be removed in a future version of perl.</p>
