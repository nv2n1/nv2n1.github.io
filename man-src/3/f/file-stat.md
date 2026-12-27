---
title: "File::stat(3)"
name: "file-stat"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-stat/"
description: "File::stat – by-name interface to Perl's built-in stat() functions"
---

<p>File::stat – by-name interface to Perl's built-in stat() functions</p> <h2>SYNOPSIS</h2>
<pre><code> use File::stat;
 my $st = stat($file) or die "No $file: $!";
 if ( ($st-&gt;mode &amp; 0111) &amp;&amp; ($st-&gt;nlink &gt; 1) ) {
     print "$file is executable with lotsa links\n";
 } 
 if ( -x $st ) {
     print "$file is executable\n";
 }
 use Fcntl "S_IRUSR";
 if ( $st-&gt;cando(S_IRUSR, 1) ) {
     print "My effective uid can read $file\n";
 }
 use File::stat qw(:FIELDS);
 stat($file) or die "No $file: $!";
 if ( ($st_mode &amp; 0111) &amp;&amp; ($st_nlink &gt; 1) ) {
     print "$file is executable with lotsa links\n";
 }</code></pre><h2>DESCRIPTION</h2>
<p>This module's default exports override the core <b>stat()</b> and <b>lstat()</b> functions, replacing them with versions that return &quot;File::stat&quot; objects. This object has methods that return the similarly named structure field name from the <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2) function; namely, dev, ino, mode, nlink, uid, gid, rdev, size, atime, mtime, ctime, blksize, and blocks.</p>
<p>As of version 1.02 (provided with perl 5.12) the object provides &quot;-X&quot; overloading, so you can call filetest operators (&quot;-f&quot;, &quot;-x&quot;, and so on) on it. It also provides a &quot;-&gt;cando&quot; method, called like</p>

<pre> $st-&gt;cando( ACCESS, EFFECTIVE )
</pre>
<p>where <i>ACCESS</i> is one of &quot;S_IRUSR&quot;, &quot;S_IWUSR&quot; or &quot;S_IXUSR&quot; from the Fcntl module, and <i>EFFECTIVE</i> indicates whether to use effective (true) or real (false) ids. The method interprets the &quot;mode&quot;, &quot;uid&quot; and &quot;gid&quot; fields, and returns whether or not the current process would be allowed the specified access.</p>
<p>If you don't want to use the objects, you may import the &quot;-&gt;cando&quot; method into your namespace as a regular function called &quot;stat_cando&quot;. This takes an arrayref containing the return values of &quot;stat&quot; or &quot;lstat&quot; as its first argument, and interprets it for you.</p>
<p>You may also import all the structure fields directly into your namespace as regular variables using the :FIELDS import tag. (Note that this still overrides your <b>stat()</b> and <b>lstat()</b> functions.) Access these fields as variables named with a preceding &quot;st_&quot; in front their method names. Thus, &quot;$stat_obj-&gt;dev()&quot; corresponds to $st_dev if you import the fields.</p>
<p>To access this functionality without the core overrides, pass the &quot;use&quot; an empty import list, and then access function functions with their full qualified names. On the other hand, the built-ins are still available via the &quot;CORE::&quot; pseudo-package.</p> <h2>BUGS</h2>
<p>As of Perl 5.8.0 after using this module you cannot use the implicit $_ or the special filehandle &quot;_&quot; with <b>stat()</b> or <b>lstat()</b>, trying to do so leads into strange errors. The workaround is for $_ to be explicit</p>

<pre>    my $stat_obj = stat $_;
</pre>
<p>and for &quot;_&quot; to explicitly populate the object using the unexported and undocumented <b>populate()</b> function with <b>CORE::stat()</b>:</p>

<pre>    my $stat_obj = File::stat::populate(CORE::stat(_));
</pre> <h2>ERRORS</h2>
<dl> 
<dt>-%s is not implemented on a File::stat object</dt> 
<dd>The filetest operators &quot;-t&quot;, &quot;-T&quot; and &quot;-B&quot; are not implemented, as they require more information than just a stat buffer.</dd>
</dl> <h2>WARNINGS</h2>
<p>These can all be disabled with</p>

<pre>    no warnings &quot;File::stat&quot;;
</pre>
<dl> 
<dt>File::stat ignores use filetest 'access'</dt> 
<dd>You have tried to use one of the &quot;-rwxRWX&quot; filetests with &quot;use filetest 'access'&quot; in effect. &quot;File::stat&quot; will ignore the pragma, and just use the information in the &quot;mode&quot; member as usual.</dd> 
<dt>File::stat ignores VMS ACLs</dt> 
<dd>VMS systems have a permissions structure that cannot be completely represented in a stat buffer, and unlike on other systems the builtin filetest operators respect this. The &quot;File::stat&quot; overloads, however, do not, since the information required is not available.</dd>
</dl> <h2>NOTE</h2>
<p>While this class is currently implemented using the Class::Struct module to build a struct-like class, you shouldn't rely upon this.</p> <h2>AUTHOR</h2>
<p>Tom Christiansen</p>
