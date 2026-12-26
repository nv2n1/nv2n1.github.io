---

title: "clamsubmit(1)"
name: "clamsubmit"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clamsubmit/"
description: "clamsubmit – File submission utility for ClamAV"
---

<p>clamsubmit – File submission utility for ClamAV</p> <h2>SYNOPSIS</h2>
<pre><code>clamsubmit [options]</code></pre><h2>DESCRIPTION</h2>
<p>clamsubmit submits files to Sourcefire for further analysis.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, -?</b></dt> 
<dd>Display help to stderr and exit.</dd> 
<dt><b>-e EMAIL</b></dt> 
<dd>Required option for setting the email address for the submission.</dd> 
<dt><b>-n FILE</b></dt> 
<dd>Submit a file that reports as a false negative (ClamAV reports CLEAN). FILE can be - to specify stdin. Mutually exclusive with -p.</dd> 
<dt><b>-N NAME</b></dt> 
<dd>Required option for setting the name of the sender for the submission.</dd> 
<dt><b>-p FILE</b></dt> 
<dd>Submit a file that reports as a false positive (ClamAV flags the file as virus). FILE can be - to specify stdin. Mutually exclusive with -n.</dd> 
<dt><b>-V VIRUS</b></dt> 
<dd>The name of the virus detected as false positive. This option is required for false positive submissions.  </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>clamsubmit uses the following environment variables:</p>
<dl> 
<dt><b>CURL_CA_BUNDLE</b></dt> 
<dd>(Linux/Unix only, excluding macOS) May be set to the path of a file (bundle) containing one or more CA certificates. This will override the default openssl certificate path.  </dd> 
<dt>Note that the CURL_CA_BUNDLE environment variable is also used by the curl command line tool for the same purpose.</dt> 

</dl> <h2>AUTHOR</h2>
<p>Shawn Webb &lt;swebb@sourcefire.com&gt;</p>
