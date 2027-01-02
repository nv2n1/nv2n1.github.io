---
title: "Rex::Commands::Fs(3)"
name: "rex-commands-fs"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-commands-fs/"
description: "Rex::Commands::Fs – File system commands"
---

<p>Rex::Commands::Fs – File system commands</p> <h2>DESCRIPTION</h2>
<p>With this module you can do file system tasks like creating directories, deleting or moving files, and more.</p> <h2>SYNOPSIS</h2>
<pre><code> my @files = list_files "/etc";
 unlink("/tmp/file");
 rmdir("/tmp");
 mkdir("/tmp");
 my %stat = stat("/etc/passwd");
 my $link = readlink("/path/to/a/link");
 symlink("/source", "/dest");
 rename("oldname", "newname");
 chdir("/tmp");
 is_file("/etc/passwd");
 is_dir("/etc");
 is_writeable("/tmp");
 is_writable("/tmp");
 chmod 755, "/tmp";
 chown "user", "/tmp";
 chgrp "group", "/tmp";</code></pre><h2>EXPORTED FUNCTIONS</h2> <h3>Changing content</h3>
<p>These commands are supposed to change the contents of the file system.</p>
<p><i>symlink($from, </i><i>$to</i><i>)</i></p>
<p>This function will create a symbolic link from $from to $to.</p>

<pre> task &quot;symlink&quot;, &quot;server01&quot;, sub {
   symlink(&quot;/var/www/versions/1.0.0&quot;, &quot;/var/www/html&quot;);
 };
</pre>
<p><i>ln($from, </i><i>$to</i><i>)</i></p>
<p>&quot;ln&quot; is an alias for &quot;symlink&quot;</p>
<p><i>unlink($file)</i></p>
<p>This function will remove the given $file.</p>

<pre> task &quot;unlink&quot;, &quot;server01&quot;, sub {
   unlink(&quot;/tmp/testfile&quot;);
 };
</pre>
<p><i>rm($file)</i></p>
<p>This is an alias for &quot;unlink&quot;.</p>
<p><i>rmdir($dir)</i></p>
<p>This function will remove the given directory.</p>

<pre> task &quot;rmdir&quot;, &quot;server01&quot;, sub {
   rmdir(&quot;/tmp&quot;);
 };
</pre>
<p>With Rex-0.45 and newer, please use the file resource instead.</p>

<pre> task &quot;prepare&quot;, sub {
   file &quot;/tmp&quot;,
     ensure =&gt; &quot;absent&quot;;
 };
</pre>
<p><i>mkdir($newdir)</i></p>
<p>This function will create a new directory.</p>
<p>The following options are supported:</p>
<ul> <li>owner</li> <li>group</li> <li>mode</li> <li>on_change</li>
</ul>
<p>With Rex-0.45 and newer, please use the file resource instead.</p>

<pre> task &quot;prepare&quot;, sub {
   file &quot;/tmp&quot;,
     ensure =&gt; &quot;directory&quot;,
     owner  =&gt; &quot;root&quot;,
     group  =&gt; &quot;root&quot;,
     mode   =&gt; 1777;
 };
</pre>
<p>Direct usage:</p>

<pre> task &quot;mkdir&quot;, &quot;server01&quot;, sub {
   mkdir &quot;/tmp&quot;;
   mkdir &quot;/tmp&quot;,
     owner =&gt; &quot;root&quot;,
     group =&gt; &quot;root&quot;,
     mode =&gt; 1777;
 };
</pre>
<p><i>chown($owner, </i><i>$path</i><i>)</i></p>
<p>Change the owner of a file or a directory.</p>

<pre> chown &quot;www-data&quot;, &quot;/var/www/html&quot;;
 chown &quot;www-data&quot;, &quot;/var/www/html&quot;,
                recursive =&gt; 1;
</pre>
<p>This command will not be reported.</p>
<p>If you want to use reports, please use the file resource instead.</p>
<p><i>chgrp($group, </i><i>$path</i><i>)</i></p>
<p>Change the group of a file or a directory.</p>

<pre> chgrp &quot;nogroup&quot;, &quot;/var/www/html&quot;;
 chgrp &quot;nogroup&quot;, &quot;/var/www/html&quot;,
              recursive =&gt; 1;
</pre>
<p>This command will not be reported.</p>
<p>If you want to use reports, please use the file resource instead.</p>
<p><i>chmod($mode, </i><i>$path</i><i>)</i></p>
<p>Change the permissions of a file or a directory.</p>

<pre> chmod 755, &quot;/var/www/html&quot;;
 chmod 755, &quot;/var/www/html&quot;,
          recursive =&gt; 1;
</pre>
<p>This command will not be reported.</p>
<p>If you want to use reports, please use the file resource instead.</p>
<p><i>rename($old, </i><i>$new</i><i>)</i></p>
<p>This function will rename $old to $new. Will return 1 on success and 0 on failure.</p>

<pre> task &quot;rename&quot;, &quot;server01&quot;, sub {
   rename(&quot;/tmp/old&quot;, &quot;/tmp/new&quot;);
 };
</pre>
<p><i>mv($old, </i><i>$new</i><i>)</i></p>
<p>&quot;mv&quot; is an alias for &quot;rename&quot;.</p>
<p><i>cp($source, </i><i>$destination</i><i>)</i></p>
<p>&quot;cp&quot; will copy $source to $destination recursively.</p>

<pre> task &quot;cp&quot;, &quot;server01&quot;, sub {
    cp(&quot;/var/www&quot;, &quot;/var/www.old&quot;);
 };
</pre> <h3>Not changing content</h3>
<p>These commands should not change the contents of the file system.</p>
<p><i>list_files(&quot;/path&quot;);</i></p>
<p>This function lists all entries (files, directories, ...) in a given directory and returns them as an array.</p>

<pre> task &quot;ls-etc&quot;, &quot;server01&quot;, sub {
   my @tmp_files = grep { /\.tmp$/ } list_files(&quot;/etc&quot;);
 };
</pre>
<p>This command will not be reported.</p>
<p><i>ls($path)</i></p>
<p>Just an alias for &quot;list_files&quot;.</p>
<p><i>stat($file)</i></p>
<p>This function will return a hash with the following information about a file or directory:</p>
<dl> 
<dt>mode</dt> 
 
<dt>size</dt> 
 
<dt>uid</dt> 
 
<dt>gid</dt> 
 
<dt>atime</dt> 
 
<dt>mtime</dt> 

</dl>

<pre> task &quot;stat&quot;, &quot;server01&quot;, sub {
   my %file_stat = stat(&quot;/etc/passwd&quot;);
 };
</pre>
<p>This command will not be reported.</p>
<p><i>is_file($path)</i></p>
<p>This function tests if $path is a file. Returns 1 if true, 0 if false.</p>

<pre> task &quot;isfile&quot;, &quot;server01&quot;, sub {
   if( is_file(&quot;/etc/passwd&quot;) ) {
     say &quot;it is a file.&quot;;
   }
   else {
     say &quot;hm, this is not a file.&quot;;
   }
 };
</pre>
<p>This command will not be reported.</p>
<p><i>is_dir($path)</i></p>
<p>This function tests if $path is a directory. Returns 1 if true, 0 if false.</p>

<pre> task &quot;isdir&quot;, &quot;server01&quot;, sub {
   if( is_dir(&quot;/etc&quot;) ) {
     say &quot;it is a directory.&quot;;
   }
   else {
     say &quot;hm, this is not a directory.&quot;;
   }
 };
</pre>
<p>This command will not be reported.</p>
<p><i>is_symlink($path)</i></p>
<p>This function tests if $path is a symbolic link. Returns 1 if true, 0 if false.</p>

<pre> task &quot;issym&quot;, &quot;server01&quot;, sub {
   if( is_symlink(&quot;/etc/foo.txt&quot;) ) {
     say &quot;it is a symlink.&quot;;
   }
   else {
     say &quot;hm, this is not a symlink.&quot;;
   }
 };
</pre>
<p>This command will not be reported.</p>
<p><i>is_readable($path)</i></p>
<p>This function tests if $path is readable. It returns 1 if true, 0 if false.</p>

<pre> task &quot;readable&quot;, &quot;server01&quot;, sub {
   if( is_readable(&quot;/etc/passwd&quot;) ) {
     say &quot;passwd is readable&quot;;
   }
   else {
     say &quot;not readable.&quot;;
   }
 };
</pre>
<p>This command will not be reported.</p>
<p><i>is_writable($path)</i></p>
<p>This function tests if $path is writable. It returns 1 if true, 0 if false.</p>

<pre> task &quot;writable&quot;, &quot;server01&quot;, sub {
   if( is_writable(&quot;/etc/passwd&quot;) ) {
     say &quot;passwd is writable&quot;;
   }
   else {
     say &quot;not writable.&quot;;
   }
 };
</pre>
<p>This command will not be reported.</p>
<p><i>is_writeable($file)</i></p>
<p>This is only an alias for &quot;is_writable&quot;.</p>
<p><i>readlink($link)</i></p>
<p>If $link is a symbolic link, returns the path it resolves to, and die()s otherwise.</p>

<pre> task &quot;islink&quot;, &quot;server01&quot;, sub {
   my $link;
   eval {
     $link = readlink(&quot;/tmp/testlink&quot;);
   };
   say &quot;this is a link&quot; if($link);
 };
</pre>
<p>This command will not be reported.</p>
<p><i>chdir($newdir)</i></p>
<p>This function will change the working directory to $newdir. This function currently works only locally.</p>

<pre> task &quot;chdir&quot;, &quot;server01&quot;, sub {
   chdir(&quot;/tmp&quot;);
 };
</pre>
<p>This command will not be reported.</p>
<p><i>cd($newdir)</i></p>
<p>This is an alias of &quot;chdir&quot;.</p>
<p><i>df([$device])</i></p>
<p>This function returns a hash reference which reflects the output of &quot;df&quot;.</p>

<pre> task &quot;df&quot;, &quot;server01&quot;, sub {
    my $df = df();
    my $df_on_sda1 = df(&quot;/dev/sda1&quot;);
 };
</pre>
<p>This command will not be reported.</p>
<p><i>du($path)</i></p>
<p>Returns the disk usage of $path.</p>

<pre> task &quot;du&quot;, &quot;server01&quot;, sub {
   say &quot;size of /var/www: &quot; . du(&quot;/var/www&quot;);
 };
</pre>
<p>This command will not be reported.</p>
<p><i>mount($device, </i><i>$mount_point</i><i>, </i><i>@options</i><i>)</i></p>
<p>Mount devices.</p>

<pre> task &quot;mount&quot;, &quot;server01&quot;, sub {
   mount &quot;/dev/sda5&quot;, &quot;/tmp&quot;;
   mount &quot;/dev/sda6&quot;, &quot;/mnt/sda6&quot;,
          ensure    =&gt; &quot;present&quot;,
          type      =&gt; &quot;ext3&quot;,
          options   =&gt; [qw/noatime async/],
          on_change =&gt; sub { say &quot;device mounted&quot;; };
   #
   # mount persistent with entry in /etc/fstab
   mount &quot;/dev/sda6&quot;, &quot;/mnt/sda6&quot;,
          ensure     =&gt; &quot;persistent&quot;,
          type       =&gt; &quot;ext3&quot;,
          options    =&gt; [qw/noatime async/],
          on_change  =&gt; sub { say &quot;device mounted&quot;; };
   # to umount a device
   mount &quot;/dev/sda6&quot;, &quot;/mnt/sda6&quot;,
          ensure =&gt; &quot;absent&quot;;
 };
</pre>
<p>In order to be more aligned with &quot;mount&quot; terminology, the previously used &quot;fs&quot; option has been deprecated in favor of the &quot;type&quot; option. The &quot;fs&quot; option is still supported and works as previously, but Rex prints a warning if it is being used. There's also a warning if both &quot;fs&quot; and &quot;type&quot; options are specified, and in this case &quot;type&quot; will be used.</p>
<p><i>umount($mount_point)</i></p>
<p>Unmount device.</p>

<pre> task &quot;umount&quot;, &quot;server01&quot;, sub {
   umount &quot;/tmp&quot;;
 };
</pre>
<p><i>glob($glob)</i></p>
<p>Returns the list of filename expansions for $glob as Perl's built-in glob &lt;https://perldoc.perl.org/functions/glob.html&gt; would do.</p>

<pre> task &quot;glob&quot;, &quot;server1&quot;, sub {
   my @files_with_p = grep { is_file($_) } glob(&quot;/etc/p*&quot;);
 };
</pre>
<p>This command will not be reported.</p>
