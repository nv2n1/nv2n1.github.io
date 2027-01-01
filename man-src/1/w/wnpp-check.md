---
title: "wnpp-check(1)"
name: "wnpp-check"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wnpp-check/"
description: "wnpp-check – check if a package is being packaged or if this has been requested"
---

<p>wnpp-check – check if a package is being packaged or if this has been requested</p> <h2>SYNOPSIS</h2>
<pre><code>wnpp-check [--exact] package ...
wnpp-check --help|--version</code></pre><h2>DESCRIPTION</h2>
<p><b>wnpp-check</b> downloads the lists of packages which are listed as being packaged (ITPed) or for which a package has been requested (RFPed) from the WNPP website and lists any packages supplied on the command line which appear in those lists.</p>
<p>Note that WNPP, and therefore <b>wnpp-check</b>'s output, is source package based.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--exact</b>, <b>-e</b></dt> 
<dd>Require an exact package name match, rather than the default substring match.</dd> 
<dt><b>--help</b>, <b>-h</b></dt> 
<dd>Show a summary of options.</dd> 
<dt><b>--version</b>, <b>-v</b></dt> 
<dd>Show version and copyright information.</dd>
</dl> <h2>SEE ALSO</h2>
<p>https://www.debian.org/devel/wnpp</p> <h2>EXIT STATUS</h2>
<dl> 
<dt>0</dt> 
<dd>None of the packages supplied has an open ITP or RFP</dd> 
<dt>1</dt> 
<dd>Either an error occurred or at least one package supplied has an open ITP or RFP</dd>
</dl> <h2>AUTHOR</h2>
<p><b>wnpp-check</b> was written by David Paleino &lt;d.paleino@gmail.com&gt;; this man page was written by Adam D. Barratt &lt;adam@adam-barratt.org.uk&gt; for the devscripts package. <b>wnpp-check</b> was originally based on <b>wnpp-alert</b>, which was written by Arthur Korn &lt;arthur@korn.ch&gt; and modified by Julian Gilbey &lt;jdg@debian.org&gt; for the devscripts package. Both scripts are in the public domain.</p>
