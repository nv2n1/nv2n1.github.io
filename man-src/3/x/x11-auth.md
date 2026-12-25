---
title: "X11::Auth(3)"
name: "x11-auth"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x11-auth/"
description: "X11::Auth – Perl module to read X11 authority files"
---

<p>X11::Auth – Perl module to read X11 authority files</p> <h2>SYNOPSIS</h2>
<pre><code>  require X11::Auth;
  $a = new X11::Auth;
  ($auth_type, $auth_data) = $a-&gt;get_by_host($host, $disp_num);</code></pre><h2>DESCRIPTION</h2>
<p>This module is an approximate perl replacement for the libXau C library and the <b><a href="/docs/linux/man/1-xauth/">xauth</a></b>(1) program. It reads and interprets the files (usually '~/.Xauthority') that hold authorization data used in connecting to X servers. Since it was written mainly for the use of X11::Protocol, its functionality is currently restricted to reading, not writing, of these files.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  $auth = X11::Auth-&gt;new;
  $auth = X11::Auth-&gt;open($filename);
</pre>
<p>Open an authority file, and create an object to handle it. The filename will be taken from the XAUTHORITY environment variable, if present, or '.Xauthority' in the user's home directory, or it may be overridden by an argument. 'open' may be used as a synonym.</p> <h3>get_one</h3>
<pre>  ($family, $host_addr, $display_num, $auth_name, $auth_data)
     = $auth-&gt;get_one;
</pre>
<p>Read one entry from the file. Returns a null list at end of file. $family is usually 'Internet' or 'Local', and $display_num can be any string.</p> <h3>get_all</h3>
<pre>  @auth_data = $auth-&gt;get_all;
</pre>
<p>Read all of the entries in the file. Each member of the array returned is an array ref similar to the list returned by <b>get_one()</b>.</p> <h3>get_by_host</h3>
<pre>  ($auth_name, $auth_data)
     = $auth-&gt;get_by_host($host, $family, $display_num);
</pre>
<p>Get authentication data for a connection of type $family to display $display_num on $host. If $family is 'Internet', the host will be translated into an appropriate address by <b>gethostbyname()</b>. If no data is found, returns an empty list.</p> <h2>COMPATIBILITY</h2>
<p>The following table shows the (rough) correspondence between libXau calls and X11::Auth methods:</p>

<pre>  libXau                     X11::Auth
  ------                     ---------
  XauFileName                $ENV{XAUTHORITY}
                             || &quot;$ENV{HOME}/.Xauthority&quot;
  fopen(XauFileName(), &quot;rb&quot;) $auth = new X11::Auth
  XauReadAuth                $auth-&gt;get_one
  XauWriteAuth
  XauGetAuthByAddr           $auth-&gt;get_by_host
  XauGetBestAuthByAddr 
  XauLockAuth
  XauUnlockAuth
  XauDisposeAuth
</pre> <h2>AUTHOR</h2>
<p>Stephen McCamant &lt;SMCCAM@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), X11::Protocol, <b><a href="/docs/linux/man/3-xau/">Xau</a></b>(3), <b><a href="/docs/linux/man/1-xauth/">xauth</a></b>(1), lib/Xau/README in the X11 source distribution.</p>
