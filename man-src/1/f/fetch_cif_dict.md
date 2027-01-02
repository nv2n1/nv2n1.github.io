---
title: "fetch_cif_dict(1)"
name: "fetch_cif_dict"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fetch_cif_dict/"
description: "fetch_cif_dict – fetch cif_core.dic from the IUCr FTP site if non-expired local copy does not exist."
---

<p>fetch_cif_dict – fetch cif_core.dic from the IUCr FTP site if non-expired local copy does not exist.</p>
 <h2>SYNOPSIS</h2>
<pre><code>fetch_cif_dict --options</code></pre><h2>DESCRIPTION</h2>
<p>Fetch cif_core.dic from the IUCr FTP site if non-expired local copy does not exist.</p>
 <h2>OPTIONS</h2>
<p>--cache-duration 432000 <br/> Time in seconds, for which the file will remain <br/> untouched unless forced to do otherwise <br/> (see --force-overwrite) (default: 432000).</p>
<p>--mail-address fetcher@mail.com <br/> The e-mail address that will be used passed to the FTP <br/> server as an identifier of the client using the service. <br/> It is not mandatory and there is no default, but we <br/> insist you to declare it.</p>
<p>--force-overwrite <br/> Disregard local file modification time and cache duration <br/> values while fetching the requested file.</p>
<p>--no-force-overwrite <br/> Respect local file modification time and cache duration <br/> values while fetching the requested file (default).</p>
<p>--silent, --quiet <br/> Suppress additional messages about the progress of the <br/> script. Only fatal errors will be printed.</p>
<p>--verbose, --no-quiet <br/> Print additional messages about the progress of the <br/> script.</p>
<p>--help, --usage <br/> Output a short usage message (this message) and exit.</p>
<p>--version <br/> Output version information and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report fetch_cif_dict bugs using e-mail: cod-bugs@ibt.lt</p>
