---
title: "flickr_dump_stored_config(1)"
name: "flickr_dump_stored_config"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flickr_dump_stored_config/"
description: "flickr_dump_stored_config – script to display contents of a Flickr::API storable configuration file."
---

<p>flickr_dump_stored_config – script to display contents of a Flickr::API storable configuration file.</p> <h2>SYNOPSIS</h2>
<pre><code>  flickr_dump_stored_config [/path/to/file or --config_in=Config-File_to_dump]</code></pre><h2>OPTIONS</h2> <h3>Required:</h3>
<dl> 
<dt>Either a <b>/path/to/config/file</b> or</dt> 
 
<dt><b>--config_in</b> pointing to the stored Flickr config file.</dt> 
 
<dt><b>--help</b> as expected</dt> 
 
<dt><b>--usage</b></dt> 
 
<dt><b>--man</b></dt> 

</dl> <h2>DESCRIPTION</h2>
<p>This script is a lightweight way to dump the contents of a Flickr::API storable configuration. It does not <i>use Flickr::API;</i> and sticks to modules from perl core so that it can be used prior to --and perhaps in conjunction with-- installation and testing of the Flickr::API module.</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2015-2016, Louis B. Moore &quot;&lt;lbmoore@cpan.org&gt;&quot;.</p>
<p>This program is released under the Artistic License 2.0 by The Perl Foundation.</p> <h2>SEE ALSO</h2>
<p>The README in the Flickr::API distribution.</p>
