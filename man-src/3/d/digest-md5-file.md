---
title: "Digest::MD5::File(3)"
name: "digest-md5-file"
section: "3"
letter: "d"
url: "/docs/linux/man/3-digest-md5-file/"
description: "Digest::MD5::File – Perl extension for getting MD5 sums for files and urls."
---

<p>Digest::MD5::File – Perl extension for getting MD5 sums for files and urls.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Digest::MD5::File qw(dir_md5_hex file_md5_hex url_md5_hex);
    my $md5 = Digest::MD5-&gt;new;
    $md5-&gt;addpath('/path/to/file');
    my $digest = $md5-&gt;hexdigest;
    my $digest = file_md5($file);
    my $digest = file_md5_hex($file);
    my $digest = file_md5_base64($file);
    my $md5 = Digest::MD5-&gt;new;
    $md5-&gt;addurl('http://www.tmbg.com/tour.html');
    my $digest = $md5-&gt;hexdigest;
    my $digest = url_md5($url);
    my $digest = url_md5_hex($url);
    my $digest = url_md5_base64($url);
  
    my $md5 = Digest::MD5-&gt;new;
    $md5-&gt;adddir('/directory');
    my $digest = $md5-&gt;hexdigest;
    my $dir_hashref = dir_md5($dir);    
    my $dir_hashref = dir_md5_hex($dir);    
    my $dir_hashref = dir_md5_base64($dir);</code></pre><h2>DESCRIPTION</h2>
<pre>  Get MD5 sums for files of a given path or content of a given url.
</pre> <h2>EXPORT</h2>
<p>None by default. You can export any file_* dir_*, or url_* function and anything Digest::MD5 can export.</p>

<pre>   use Digest::MD5::File qw(md5 md5_hex md5_base64); # 3 Digest::MD5 functions
   print md5_hex('abc123'), &quot;\n&quot;;
   print md5_base64('abc123'), &quot;\n&quot;;
</pre> <h2>OBJECT METHODS</h2> <h3><b>addpath()</b></h3>
<pre>    my $md5 = Digest::MD5-&gt;new;
    $md5-&gt;addpath('/path/to/file.txt') 
        or die &quot;file.txt is not where you said: $!&quot;;
</pre>
<p>or you can add multiple files by specifying an array ref of files:</p>

<pre>    $md5-&gt;addpath(\@files);
</pre> <h3><b>adddir()</b></h3>
<p><b>addpath()</b>s each file in a directory recursively. Follows the same rules as the dir_* functions.</p>

<pre>    my $md5 = Digest::MD5-&gt;new;
    $md5-&gt;adddir('/home/tmbg/') 
        or die &quot;See warning above to see why I bailed: $!&quot;;
</pre> <h3><b>addurl()</b></h3>
<pre>    my $md5 = Digest::MD5-&gt;new;
    $md5-&gt;addurl('http://www.tmbg.com/tour.html')
        or die &quot;They Must Be not on tour&quot;;
</pre> <h2>file_* functions</h2>
<p>Get the digest in variouse formats of $file. If file does not exist or is a directory it croaks (See NOFATALS for more info)</p>

<pre>    my $digest = file_md5($file) or warn &quot;$file failed: $!&quot;;
    my $digest = file_md5_hex($file) or warn &quot;$file failed: $!&quot;;
    my $digest = file_md5_base64($file) or warn &quot;$file failed: $!&quot;;
</pre> <h2>dir_* functions</h2>
<p>Returns a hashref whose keys are files relative to the given path and the values are the MD5 sum of the file or and empty string if a directory. It recurses through the entire depth of the directory. Symlinks to files are just <b>addpath()</b>d and symlinks to directories are followed.</p>

<pre>    my $dir_hashref = dir_md5($dir) or warn &quot;$dir failed: $!&quot;;
    my $dir_hashref = dir_md5_hex($dir) or warn &quot;$dir failed: $!&quot;;
    my $dir_hashref = dir_md5_base64($dir) or warn &quot;$dir failed: $!&quot;;
</pre> <h2>url_* functions</h2>
<p>Get the digest in various formats of the content at $url (Including, if $url points to directory, the directory listing content). Returns undef if url fails (IE if LWP::UserAgent's $res-&gt;is_success is false)</p>

<pre>    my $digest = url_md5($url) or warn &quot;$url failed&quot;; 
    my $digest = url_md5_hex($url) or warn &quot;$url failed&quot;;
    my $digest = url_md5_base64($url) or warn &quot;$url failed&quot;;
</pre> <h2>SPECIAL SETTINGS</h2> <h3>BINMODE</h3>
<p>By default files are opened in binmode. If you do not want to do this you can unset it a variety of ways:</p>

<pre>    use Digest::MD5::File qw(-nobin);
</pre>
<p>or</p>

<pre>    $Digest::MD5::File::BINMODE = 0;
</pre>
<p>or at the function/method level by specifying its value as the second argument:</p>

<pre>    $md5-&gt;addpath($file,0);
    my $digest = file_md5_hex($file,0);
</pre> <h3>UTF8</h3>
<p>In some cases you may want to have your data utf8 encoded, you can do this the following ways:</p>

<pre>    use Digest::MD5::File qw(-utf8);
</pre>
<p>or</p>

<pre>    $Digest::MD5::File::UTF8 = 1;
</pre>
<p>or at the function/method level by specifying its value as the third argument for files and second for urls:</p>

<pre>    $md5-&gt;addpath($file,$binmode,1);
    my $digest = file_md5_hex($file,$binmode,1);
    $md5-&gt;addurl($url,1);
    url_md5_hex($url,1);
</pre>
<p>It use's Encode's <b>encode_utf8()</b> function to do the encoding. So if you do not have Encode (pre 5.7.3) this won't work :)</p> <h3>NOFATALS</h3>
<p>Instead of croaking it will return undef if you set NOFATALS to true.</p>
<p>You can do this two ways:</p>

<pre>    $Digest::MD5::File::NOFATALS = 1;
</pre>
<p>or the -nofatals flag:</p>

<pre>    use Digest::MD5::File qw(-nofatals);
    my $digest = file_md5_hex($file) or die &quot;$file failed&quot;;
</pre>
<p>$! is not set so its not really helpful if you <b>die()</b>.</p> <h2>SEE ALSO</h2>
<p>Digest::MD5, Encode, LWP::UserAgent</p> <h2>AUTHOR</h2>
<p>Daniel Muey, &lt;http://drmuey.com/cpan_contact.pl&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2005 by Daniel Muey</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
