---

title: "fstrcmp(1)"
name: "fstrcmp"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fstrcmp/"
description: "fstrcmp – fuzzy comparison of strings"
---

<p>fstrcmp – fuzzy comparison of strings</p> <h2>SYNOPSIS</h2>
<p>fstrcmp [ -p ] first‐string second‐string</p><p>fstrcmp -w first‐string second‐string</p><p>fstrcmp -a first‐file second‐file</p><p>fstrcmp -s needle haystack...</p><p>fstrcmp --version</p><h2>DESCRIPTION</h2>
<p>The fstrcmp command is used to make fuzzy comparisons between strings. The “edit distance” between the strings is printed, with 0.0 meaning the strings are utterly un‐alike, and 1.0 meaning the strings are identical.</p>
<p>You may need to quote the string to insulate them from the shell.</p> <h2>OPTIONS</h2>
<p>The fstrcmp command understands the following options:</p>
<dl> 
<dt><b>-a</b></dt> 
 
<dt><b>--files-as-bytes</b></dt> 
<dd>This option is used to compare two files as arrays of bytes. See <i><a href="/docs/linux/man/3-fmemcmp/">fmemcmp</a></i>(3) for more information.</dd> 
<dt><b>-p</b></dt> 
 
<dt><b>--pair</b></dt> 
<dd>This option is used to compare two strings as arrays of bytes. This is the default. See <i><a href="/docs/linux/man/3-fstrcmp/">fstrcmp</a></i>(3) for more information.</dd> 
<dt><b>-s</b></dt> 
 
<dt><b>--select</b></dt> 
<dd>This option is used to select the closest <i>needle</i> from the provided <i>haystack</i> alternatives. The most similar (single) choice is printed. If none are particularly similar, nothing is printed. See <i><a href="/docs/linux/man/3-fstrcmp/">fstrcmp</a></i>(3) for more information. See below for example.</dd> 
<dt><b>-V</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>This option may be used to print the version of the fstrcmp command, and then exit.</dd> 
<dt><b>-w</b></dt> 
 
<dt><b>--wide-pair</b></dt> 
<dd>This option is used to compare two multi‐byte character strings. See <i><a href="/docs/linux/man/3-fstrcoll/">fstrcoll</a></i>(3) for more information.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The fstrcmp command exits with status 1 on any error. The fstrcmp command only exits with status 0 if there are no errors.</p> <h2>EXAMPLE</h2>
<p>The <i>fstrcmp --select</i> option may be used in a shell script to improve error messages.</p> <pre>case &quot;$action&quot; in
start)
    start
    ;;
stop)
    stop
    ;;
restart)
    stop
    start
    ;;
*)
    echo &quot;$0: action \&quot;$action\&quot; unknown&quot; 1&gt;&amp;2
    guess=`fstrcmp --select &quot;$action&quot; stop start restart`
    if [ &quot;$guess&quot; ]
    then
        echo &quot;$0: did you mean \&quot;$guess\&quot; instead?&quot; 1&gt;&amp;2
    fi
    exit 1
    ;;
esac
</pre><p>Thus, the error message frequently suggests the correct action in the face of simple finger problems on the command line.</p><h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/3-fstrcmp/">fstrcmp</a></i>(3)</dt> 
<dd>fuzzy comparison of strings</dd> 
<dt><i><a href="/docs/linux/man/3-fstrcoll/">fstrcoll</a></i>(3)</dt> 
<dd>fuzzy comparison of two multi‐byte character strings</dd> 
<dt><i><a href="/docs/linux/man/3-fstrcmpi/">fstrcmpi</a></i>(3)</dt> 
<dd>fuzzy comparison of strings, integer variation</dd>
</dl> <h2>COPYRIGHT</h2>
<p>fstrcmp version 0.7 <br/> Copyright (C) 2009 Peter Miller <br/> Peter Miller &lt;pmiller@opensource.org.au&gt;</p>
<p>The comparison code is derived from the fuzzy comparison functions in GNU Gettext 0.17. The GNU Gettext comparison functions were, in turn, derived from GNU Diff 2.7.</p>
<p>Copyright (C) 1988-2009 Free Software Foundation</p>
