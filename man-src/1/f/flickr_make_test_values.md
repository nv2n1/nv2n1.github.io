---
title: "flickr_make_test_values(1)"
name: "flickr_make_test_values"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flickr_make_test_values/"
description: "flickr_make_test_values – script to assist with testing the Flickr::API"
---

<p>flickr_make_test_values – script to assist with testing the Flickr::API</p> <h2>SYNOPSIS</h2>
<pre><code>  flickr_make_test_values --values_out=file_to_build [--values_in=existing_file]</code></pre><h2>OPTIONS</h2> <h3>Required:</h3>
<dl> 
<dt><b>--values_out</b> points to where to create the stored Flickr values file</dt> 

</dl> <h3>Optional:</h3>
<dl> 
<dt><b>--values_in</b> points to the optional input values file to use as a base for the <i>--values_out</i> file you are creating.</dt> 
 
<dt><b>--help</b> as expected</dt> 
 
<dt><b>--usage</b></dt> 
 
<dt><b>--man</b></dt> 

</dl> <h2>DESCRIPTION</h2>
<p>This script is a lightweight method to assemble key/value pairs for testing the Flickr::API. It is used to build a file for the <b>make test</b> portion of installation. It does not <i>use Flickr::API;</i> and sticks to modules from perl core so that it can be used prior to-- and perhaps in conjunction with-- installation and testing of the Flickr::API module.</p>
<p>When you <b>make test</b>, add the environment variable MAKETEST_VALUES, pointing to the key/values file you specified. The command should look something like:</p>

<pre>  make test MAKETEST_VALUES=/home/myusername/test-flickr-values.txt
</pre>
<p>or</p>

<pre>  make test MAKETEST_VALUES=/home/myusername/test-flickr-values.txt \
          MAKETEST_OAUTH_CFG=/home/myusername/test-flickr-oauth.st
</pre> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2015, Louis B. Moore &quot;&lt;lbmoore@cpan.org&gt;&quot;.</p>
<p>This program is released under the Artistic License 2.0 by The Perl Foundation.</p> <h2>SEE ALSO</h2>
<p>The README in the Flickr::API distribution.</p>
