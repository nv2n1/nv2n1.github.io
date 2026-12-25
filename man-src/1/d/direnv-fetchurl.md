---
title: "direnv-fetchurl(1)"
name: "direnv-fetchurl"
section: "1"
letter: "d"
url: "/docs/linux/man/1-direnv-fetchurl/"
description: "direnv fetchurl – Fetch a URL to disk"
---

<p>direnv fetchurl – Fetch a URL to disk</p>
 <h2>SYNOPSIS</h2>
<pre><code>direnv fetchurl []</code></pre><h2>DESCRIPTION</h2>
<p>This command downloads the given URL into a fixed disk location, based on the content of the retrieved file.</p>

<p>This has been introduced to avoid a dependency on <b>curl</b> or <b>wget</b>, while also promoting a more secure way to fetch data from the Internet. Use this instead of <b>curl &lt;url&gt; | sh</b>.</p>

<p>This command has two modes of operation:</p>
<dl> 
<dt> 1.</dt> 
<dd>Just pass the URL to discover the integrity hash.</dd> 
<dt> 2.</dt> 
<dd>Pass the URL <i>and</i> the integrity hash to get back the on-disk location.  </dd>
</dl>
<p>Since the on-disk location is based on the hash, it also acts as a cache. One implication of this design is that URLs must be stable and always return the same content.</p>

<p>Downloaded files are marked as read-only and executable so it can also be used to fetch and execute static binaries.</p>
 <h2>OPTIONS</h2><p> A HTTP URL that returns content on HTTP GET requests. 301 and other <br/> redirects are followed.</p>

<p> <br/> When passed, the integrity of the retrieved content will be validated <br/> against the given hash. The hash encoding is based on the SRI W3C <br/> specification (see https://www.w3.org/TR/SRI/ ).</p>
 <h2>OUTPUT</h2>
<p><i>direnv fetchurl</i> outputs different content based on the argument.</p>

<p>If the <b>integrity-hash</b> is being passed, it will output the path to the on-disk location, if the retrieval was successful.</p>

<p>If only the <b>url</b> is being passed, it will output the hash as well as some human-readable instruction. If stdout is not a tty, only the hash will be displayed.</p>
 <h2>EXAMPLE</h2>
<pre>$ ./direnv fetchurl https://releases.nixos.org/nix/nix-2.3.7/install
Found hash: sha256-7Gxl5GzI9juc/U30Igh/pY+p6+gj5Waohfwql3jHIds=
Invoke fetchurl again with the hash as an argument to get the disk location:
  direnv fetchurl &quot;https://releases.nixos.org/nix/nix-2.3.7/install&quot; &quot;sha256-7Gxl5GzI9juc/U30Igh/pY+p6+gj5Waohfwql3jHIds=&quot;
  #=&gt; /home/zimbatm/.cache/direnv/cas/sha256-7Gxl5GzI9juc_U30Igh_pY+p6+gj5Waohfwql3jHIds=
</pre>
 <h2>ENVIRONMENT VARIABLES</h2>
<p><b>XDG_CACHE_HOME</b> <br/> This variable is used to select the on-disk location of the fetched URLs <br/> as <b>$XDG_CACHE_HOME/direnv/cas</b>. If <b>XDG_CACHE_HOME</b> is unset or empty, <br/> defaults to <b>$HOME/.cache</b>.</p>
 <h2>COPYRIGHT</h2>
<p>MIT licence - Copyright (C) 2019 @zimbatm and contributors</p>
 <h2>SEE ALSO</h2>
<p>direnv-stdlib(1)</p>
