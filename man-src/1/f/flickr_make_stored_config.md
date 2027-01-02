---
title: "flickr_make_stored_config(1)"
name: "flickr_make_stored_config"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flickr_make_stored_config/"
description: "flickr_make_stored_config – script to assist with testing and using the Flickr::API"
---

<p>flickr_make_stored_config – script to assist with testing and using the Flickr::API</p> <h2>SYNOPSIS</h2>
<pre><code>  flickr_make_stored_config --config_out=Config-File_to_build [--config_in=file  --consumer_key=...]</code></pre><h2>OPTIONS</h2> <h3>Required:</h3>
<dl> 
<dt><b>--config_out</b> points to where to create the stored Flickr config file</dt> 

</dl> <h3>Optional:</h3>
<dl> 
<dt><b>--config_in</b> points to the optional input config file to use as a base for the <i>--config_out</i> file you are creating.</dt> 
 
<dt><b>--api_type</b> either <i>flickr</i> for the original, but deprecated, Flickr authentication OR <i>oauth</i> for the OAuth authentication. it defaults to <i>oauth</i></dt> 
<dd><i>For Flickr Auth</i></dd> 
<dt><b>--api_key</b> The api key when used with Flickr authentication <i>required for testing</i> <b>--key</b> still works to maintain compatibility with Flickr::API 1.10 and before, but it is saved as api_key.</dt> 
 
<dt><b>--secret</b> The api secret when used with Flickr authentication <i>required for testing</i> <b>--secret</b> still works to maintain compatibility with Flickr::API 1.10 and before, but it is saved as api_secret.</dt> 
 
<dt><b>--frob</b> The frob used in Flickr authentication</dt> 
 
<dt><b>--token</b> The auth token can be either a Flickr or OAuth Access token used with Flickr authentication</dt> 
<dd><i>For OAuth</i></dd> 
<dt><b>--consumer_key</b> The api key when used with OAuth authentication <i>required for testing</i></dt> 
 
<dt><b>--consumer_secret</b> The api secret when used with OAuth authentication <i>required for testing</i></dt> 
 
<dt><b>--callback</b> The callback uri for use in OAuth authentication</dt> 
 
<dt><b>--token_secret</b> The OAuth access token secret</dt> 
 
<dt><b>--help</b> as expected</dt> 
 
<dt><b>--usage</b></dt> 
 
<dt><b>--man</b></dt> 

</dl> <h2>DESCRIPTION</h2>
<p>This script is a lightweight method to assemble the required arguments for using the Flickr::API. It can be used to assemble the configuration(s) needed for the <b>make test</b> portion of installation. It does not <i>use Flickr::API;</i> and sticks to modules from perl core so that it can be used prior to-- and perhaps in conjunction with-- installation and testing of the Flickr::API module.</p>
<p>When you <b>make test</b>, add the environment variable MAKETEST_OAUTH_CFG, MAKETEST_FLICKR_CFG or both; each pointing to the configuration file you specified. The command should look something like:</p>

<pre>  make test MAKETEST_OAUTH_CFG=/home/myusername/test-flickr-oauth.cfg
</pre>
<p>or</p>

<pre>  make test MAKETEST_FLICKR_CFG=/home/myusername/test-flickrs-auth.cfg
</pre>
<p>or</p>

<pre>  make test MAKETEST_FLICKR_CFG=/home/myusername/test-flickrs-auth.cfg \
          MAKETEST_OAUTH_CFG=/home/myusername/test-flickr-oauth.cfg
</pre> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2015-2016, Louis B. Moore &quot;&lt;lbmoore@cpan.org&gt;&quot;.</p>
<p>This program is released under the Artistic License 2.0 by The Perl Foundation.</p> <h2>SEE ALSO</h2>
<p>The README in the Flickr::API distribution.</p>
