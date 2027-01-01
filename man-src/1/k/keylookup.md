---
title: "keylookup(1)"
name: "keylookup"
section: "1"
letter: "k"
url: "/docs/linux/man/1-keylookup/"
description: "keylookup – Fetch and Import GnuPG keys from keyservers."
---

<p>keylookup – Fetch and Import GnuPG keys from keyservers.</p>
 <h2>SYNOPSIS</h2>
<pre><code>keylookup [options] search-string</code></pre><h2>DESCRIPTION</h2>
<p><b>keylookup</b> is a wrapper around gpg --search, allowing you to search for keys on a keyserver. It presents the list of matching keys to the user and allows her to select the keys for importing into the GnuPG keyring.</p>
<p>For the search and actual import of keys GnuPG itself is called.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>--keyserver</b>=<i>keyserver</i></dt> 
<dd>Specify the keyserver to use. If no keyserver is specified, it will parse the GnuPG options file for a default keyserver to use. If no keyserver can be found, <b>keylookup</b> will abort.  </dd> 
<dt><b>--port</b>=<i>port</i></dt> 
<dd>Use a port other than 11371.  </dd> 
<dt><b>--frontend</b>=<i>frontend</i></dt> 
<dd><b>keylookup</b> supports displaying the search results with 3 different frondends. Both <b>whiptail</b> and <b>dialog</b> are interactive and allow the user to select the keys to import. The third frontend <b>plain</b> is non-interactive and just prints the keys to STDOUT. The user must then call GnuPG him/herself. <p>If available, <b>/usr/bin/dialog</b> is the default. If it is not available but <b>/usr/bin/whiptail</b> is installed, then this is used instead. If nothing else works, we'll fall back to <b>plain</b>.</p>  </dd> 
<dt><b>--importall</b></dt> 
<dd>Don't ask the user which keys to import, but instead import all keys matching the <i>search-string</i>. If this is given no frontend is needed.  </dd> 
<dt><b>--honor-http-proxy</b></dt> 
<dd>Similar to GnuP <b>keylookup</b> will only honor the <b>http_proxy</b> environment variable if this option is given. If it is not given but your GnuPG options file includes it, then <b>keylookup</b> will use it.  </dd> 
<dt><b>--help</b></dt> 
<dd>Print a brief help message and exit successfully.    </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>HOME</dt> 
<dd>Used to locate the default home directory.  </dd> 
<dt>GNUPGHOME</dt> 
<dd>If set directory used instead of &quot;~/.gnupg&quot;.  </dd> 
<dt>GNUPGBIN</dt> 
<dd>If set used as gpg binary instead of &quot;gpg&quot;.  </dd> 
<dt>http_proxy</dt> 
<dd>Only honored when the option --honor-http-proxy is set or honor-http-proxy is set in GnuPG's config file.    </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>keylookup Christian Kurz</dt> 
<dd>will query your default keyserver for Christian's keys and offer you to import them into your keyring with the dialog frontend (if available).  </dd> 
<dt>keylookup --honor-http-proxy --frontend plain wk@gnupg</dt> 
<dd>will query the default keyserver again, now using the http_proxy if the environment variable is defined and list wk@gnupg's (Werner Koch)'s key on STDOUT.  </dd> 
<dt>keylookup --keyserver pgp.mit.edu Peter Palfrader</dt> 
<dd>will now ask the keyserver pgp.mit.edu for my (Peter's) keys and display them for import in dialog.   </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>~/.gnupg/options</dt> 
<dd>GnuPG's options file where <b>keylookup</b> will take the keyserver and honor-http-proxy values from if it exists.   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1)</p>
 <h2>BUGS</h2>
<p>Please report bugs using the Debian bug tracking system at https://bugs.debian.org/.</p>

 <h2>AUTHORS</h2>
<p>Christian Kurz &lt;shorty@debian.org&gt; <br/> Peter Palfrader &lt;peter@palfrader.org&gt;</p>
