---
title: "File::Find(3)"
name: "file-find"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-find/"
description: "File::Find – Traverse a directory tree."
---

<p>File::Find – Traverse a directory tree.</p> <h2>SYNOPSIS</h2>
<pre><code>    use File::Find;
    find(\&amp;wanted, @directories_to_search);
    sub wanted { ... }
    use File::Find;
    finddepth(\&amp;wanted, @directories_to_search);
    sub wanted { ... }
    use File::Find;
    find({ wanted =&gt; \&amp;process, follow =&gt; 1 }, '.');</code></pre><h2>DESCRIPTION</h2>
<p>These are functions for searching through directory trees doing work on each file found similar to the Unix <b><a href="/docs/linux/man/1-find/">find</a></b>(1) command. &quot;File::Find&quot; exports two functions, &quot;find&quot; and &quot;finddepth&quot;. They work similarly but have subtle differences.</p>
<dl> 
<dt><b>find</b></dt> 
<dd> <pre>  find(\&amp;wanted,  @directories);
  find(\%options, @directories);
    </pre> <p>find() does a depth-first search over the given @directories in the order they are given. For each file or directory found, it calls the &amp;wanted subroutine. (See below for details on how to use the &amp;wanted function). Additionally, for each directory found, it will chdir() into that directory and continue the search, invoking the &amp;wanted function on each file or subdirectory in the directory.</p> </dd> 
<dt><b>finddepth</b></dt> 
<dd> <pre>  finddepth(\&amp;wanted,  @directories);
  finddepth(\%options, @directories);
    </pre> <p>finddepth() works just like find() except that it invokes the &amp;wanted function for a directory <i>after</i> invoking it for the directory's contents. It does a postorder traversal instead of a preorder traversal, working from the bottom of the directory tree up where find() works from the top of the tree down.</p> </dd>
</dl>
<p>Despite the name of the finddepth() function, both find() and finddepth() perform a depth-first search of the directory hierarchy.</p> <h3>%options</h3>
<p>The first argument to find() is either a code reference to your &amp;wanted function, or a hash reference describing the operations to be performed for each file. The code reference is described in &quot;The wanted function&quot; below.</p>
<p>Here are the possible <b>keys</b> for the hash:</p>
<dl> 
<dt>&quot;wanted&quot;</dt> 
<dd>The value should be a code reference. This code reference is described in &quot;The wanted function&quot; below. The &amp;wanted subroutine is mandatory.</dd> 
<dt>&quot;bydepth&quot;</dt> 
<dd>Reports the name of a directory only AFTER all its entries have been reported. Entry point finddepth() is a shortcut for specifying &quot;{ bydepth =&gt; 1 }&quot; in the first argument of find().</dd> 
<dt>&quot;preprocess&quot;</dt> 
<dd>The value should be a code reference. This code reference is used to preprocess the current directory. The name of the currently processed directory is in $File::Find::dir. Your preprocessing function is called after readdir(), but before the loop that calls the wanted() function. It is called with a list of strings (actually file/directory names) and is expected to return a list of strings. The code can be used to sort the file/directory names alphabetically, numerically, or to filter out directory entries based on their name alone. When &quot;follow&quot; or &quot;follow_fast&quot; are in effect, &quot;preprocess&quot; is a no-op.</dd> 
<dt>&quot;postprocess&quot;</dt> 
<dd>The value should be a code reference. It is invoked just before leaving the currently processed directory. It is called in void context with no arguments. The name of the current directory is in $File::Find::dir. This hook is handy for summarizing a directory, such as calculating its disk usage. When &quot;follow&quot; or &quot;follow_fast&quot; are in effect, &quot;postprocess&quot; is a no-op.</dd> 
<dt>&quot;follow&quot;</dt> 
<dd>Causes symbolic links to be followed. Since directory trees with symbolic links (followed) may contain files more than once and may even have cycles, a hash has to be built up with an entry for each file. This might be expensive both in space and time for a large directory tree. See &quot;follow_fast&quot; and &quot;follow_skip&quot; below. If either &quot;follow&quot; or &quot;follow_fast&quot; is in effect:</dd>
</dl> <ul> <li>It is guaranteed that an &quot;lstat&quot; has been called before the user's wanted() function is called. This enables fast file checks involving &quot;_&quot;. Note that this guarantee no longer holds if &quot;follow&quot; or &quot;follow_fast&quot; are not set.</li> <li>There is a variable $File::Find::fullname which holds the absolute pathname of the file with all symbolic links resolved. If the link is a dangling symbolic link, then fullname will be set to &quot;undef&quot;.</li>
</ul> 
<dl> 
<dt>&quot;follow_fast&quot;</dt> 
<dd>This is similar to &quot;follow&quot; except that it may report some files more than once. It does detect cycles, however. Since only symbolic links have to be hashed, this is much cheaper both in space and time. If processing a file more than once (by the user's wanted() function) is worse than just taking time, the option &quot;follow&quot; should be used.</dd> 
<dt>&quot;follow_skip&quot;</dt> 
<dd>&quot;follow_skip==1&quot;, which is the default, causes all files which are neither directories nor symbolic links to be ignored if they are about to be processed a second time. If a directory or a symbolic link are about to be processed a second time, &quot;File::Find&quot; dies. <p>&quot;follow_skip==0&quot; causes &quot;File::Find&quot; to die if any file is about to be processed a second time.</p> <p>&quot;follow_skip==2&quot; causes &quot;File::Find&quot; to ignore any duplicate files and directories but to proceed normally otherwise.</p> </dd> 
<dt>&quot;dangling_symlinks&quot;</dt> 
<dd>Specifies what to do with symbolic links whose target doesn't exist. If true and a code reference, will be called with the symbolic link name and the directory it lives in as arguments. Otherwise, if true and warnings are on, a warning of the form &quot;symbolic_link_name is a dangling symbolic link\n&quot; will be issued. If false, the dangling symbolic link will be silently ignored.</dd> 
<dt>&quot;no_chdir&quot;</dt> 
<dd>Does not chdir() to each directory as it recurses. The wanted() function will need to be aware of this, of course. In this case, $_ will be the same as $File::Find::name.</dd> 
<dt>&quot;untaint&quot;</dt> 
<dd>If find is used in taint-mode (&quot;-T&quot; command line switch or &quot;if EUID != UID&quot; or &quot;if EGID != GID&quot;), then internally directory names have to be untainted before they can be &quot;chdir&quot;'d to. Therefore they are checked against a regular expression &quot;untaint_pattern&quot;. Note that all names passed to the user's wanted() function are still tainted. If this option is used while not in taint-mode, &quot;untaint&quot; is a no-op.</dd> 
<dt>&quot;untaint_pattern&quot;</dt> 
<dd>See above. This should be set using the &quot;qr&quot; quoting operator. The default is set to &quot;qr|^([-+@\w./]+)$|&quot;. Note that the parentheses are vital.</dd> 
<dt>&quot;untaint_skip&quot;</dt> 
<dd>If set, a directory which fails the &quot;untaint_pattern&quot; is skipped, including all its sub-directories. The default is to &quot;die&quot; in such a case.</dd>
</dl> <h3>The wanted function</h3>
<p>The wanted() function does whatever verifications you want on each file and directory. Note that despite its name, the wanted() function is a generic callback function, and does <b>not</b> tell &quot;File::Find&quot; if a file is &quot;wanted&quot; or not. In fact, its return value is ignored.</p>
<p>The &quot;wanted&quot; function takes no arguments but rather does its work through a collection of variables.</p>
<dl> 
<dt>$File::Find::dir is the current directory name,</dt> 
 
<dt>$_ is the current filename within that directory</dt> 
 
<dt>$File::Find::name is the complete pathname to the file.</dt> 

</dl>
<p>The above variables have all been localized and may be changed without affecting data outside of the wanted function.</p>
<p>For example, when examining the file <i>/some/path/foo.ext</i> you will have:</p>

<pre>    $File::Find::dir  = /some/path/
    $_                = foo.ext
    $File::Find::name = /some/path/foo.ext
</pre>
<p>You are chdir()'d to $File::Find::dir when the function is called, unless &quot;no_chdir&quot; was specified. Note that when changing to directories is in effect, the root directory (<i>/</i>) is a somewhat special case inasmuch as the concatenation of $File::Find::dir, '/' and $_ is not literally equal to $File::Find::name. The table below summarizes all variants:</p>

<pre>              $File::Find::name  $File::Find::dir  $_
 default      /                  /                 .
 no_chdir=&gt;0  /etc               /                 etc
              /etc/x             /etc              x
 no_chdir=&gt;1  /                  /                 /
              /etc               /                 /etc
              /etc/x             /etc              /etc/x
</pre>
<p>When &quot;follow&quot; or &quot;follow_fast&quot; are in effect, there is also a $File::Find::fullname. The function may set $File::Find::prune to prune the tree unless &quot;bydepth&quot; was specified. Unless &quot;follow&quot; or &quot;follow_fast&quot; is specified, for compatibility reasons (&quot;find.pl&quot;, find2perl) there are in addition the following globals available: $File::Find::topdir, $File::Find::topdev, $File::Find::topino, $File::Find::topmode and $File::Find::topnlink.</p>
<p>This library is useful for the &quot;find2perl&quot; tool (distributed with the App::find2perl CPAN module), which when fed:</p>

<pre>  find2perl / -name .nfs\* -mtime +7 \
    -exec rm -f {} \; -o -fstype nfs -prune
</pre>
<p>produces something like:</p>

<pre> sub wanted {
    /^\.nfs.*\z/s &amp;&amp;
    (($dev, $ino, $mode, $nlink, $uid, $gid) = lstat($_)) &amp;&amp;
    int(-M _) &gt; 7 &amp;&amp;
    unlink($_)
    ||
    ($nlink || (($dev, $ino, $mode, $nlink, $uid, $gid) = lstat($_))) &amp;&amp;
    $dev &lt; 0 &amp;&amp;
    ($File::Find::prune = 1);
 }
</pre>
<p>Notice the &quot;_&quot; in the above &quot;int(-M _)&quot;: the &quot;_&quot; is a magical filehandle that caches the information from the preceding stat(), lstat(), or filetest.</p>
<p>Here's another interesting wanted function. It will find all symbolic links that don't resolve:</p>

<pre>    sub wanted {
         -l &amp;&amp; !-e &amp;&amp; print &quot;bogus link: $File::Find::name\n&quot;;
    }
</pre>
<p>Note that you may mix directories and (non-directory) files in the list of directories to be searched by the wanted() function.</p>

<pre>    find(\&amp;wanted, &quot;./foo&quot;, &quot;./bar&quot;, &quot;./baz/epsilon&quot;);
</pre>
<p>In the example above, no file in <i>./baz/</i> other than <i>./baz/epsilon</i> will be evaluated by wanted().</p>
<p>See also the script &quot;pfind&quot; on CPAN for a nice application of this module.</p> <h2>WARNINGS</h2>
<p>If you run your program with the &quot;-w&quot; switch, or if you use the &quot;warnings&quot; pragma, File::Find will report warnings for several weird situations. You can disable these warnings by putting the statement</p>

<pre>    no warnings 'File::Find';
</pre>
<p>in the appropriate scope. See warnings for more info about lexical warnings.</p> <h2>BUGS AND CAVEATS</h2>
<dl> 
<dt>$dont_use_nlink</dt> 
<dd>You can set the variable $File::Find::dont_use_nlink to 0 if you are sure the filesystem you are scanning reflects the number of subdirectories in the parent directory's &quot;nlink&quot; count. <p>If you do set $File::Find::dont_use_nlink to 0, you may notice an improvement in speed at the risk of not recursing into subdirectories if a filesystem doesn't populate &quot;nlink&quot; as expected.</p> <p>$File::Find::dont_use_nlink now defaults to 1 on all platforms.</p> </dd> 
<dt>Symlinks</dt> 
<dd>Be aware that the option to follow symbolic links can be dangerous. Depending on the structure of the directory tree (including symbolic links to directories) you might traverse a given (physical) directory more than once (only if &quot;follow_fast&quot; is in effect). Furthermore, deleting or changing files in a symbolically linked directory might cause very unpleasant surprises, since you delete or change files in an unknown directory.</dd>
</dl> <h2>HISTORY</h2>
<p>&quot;File::Find&quot; used to produce incorrect results if called recursively. During the development of perl 5.8 this bug was fixed. The first fixed version of &quot;File::Find&quot; was 1.01.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-find/">find</a></b>(1), find2perl</p>
