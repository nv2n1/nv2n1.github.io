---
title: "flickr_upload(1)"
name: "flickr_upload"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flickr_upload/"
description: "flickr_upload – Upload photos to \"flickr.com\""
---

<p>flickr_upload – Upload photos to &quot;flickr.com&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>flickr_upload [--auth] --auth_token &lt;auth_token&gt; [--title &lt;title&gt;] [--description description] [--public &lt;0|1&gt;] [--friend &lt;0|1&gt;] [--family &lt;0|1&gt;] [--tag &lt;tag&gt;] [--option key=value] [--progress]
&lt;photos...&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Batch image uploader for the Flickr.com service.</p>
<p>flickr_upload may also be useful for generating authentication tokens against other API keys/secrets (i.e. for embedding in scripts).</p> <h2>OPTIONS</h2>
<dl> 
<dt>--auth</dt> 
<dd>The &quot;--auth&quot; flag will cause flickr_upload to generate an authentication token against it's API key and secret (or, if you want, your own specific key and secret). This process requires the caller to have a browser handy so they can cut and paste a url. The resulting token should be kept somewhere like &quot;~/.flickrrc&quot; since it's necessary for actually uploading images.</dd> 
<dt>--auth_token &lt;auth_token&gt;</dt> 
<dd>Authentication token. You <b>must</b> get an authentication token using &quot;--auth&quot; before you can upload images. See the EXAMPLES section.</dd> 
<dt>--oauth</dt> 
<dd>Interactively perform OAuth authorization with Flickr. The user will get a URL to visit at Flickr at which Flickr::Upload must be granted write permissions. After granting permission, the user will be redirected to a dummy URL that contains an OAuth token and verifier. This user will paste this URL at the prompt, and flickr_upload will save the resulting credentials in &quot;~/.flickroauth.st&quot;.</dd> 
<dt>--title &lt;title&gt;</dt> 
<dd>Title to use on all the images. Optional.</dd> 
<dt>--description &lt;description&gt;</dt> 
<dd>Description to use on all the images. Optional.</dd> 
<dt>--public &lt;0|1&gt;</dt> 
<dd>Override the default &quot;is_public&quot; access control. Optional.</dd> 
<dt>--friend &lt;0|1&gt;</dt> 
<dd>Override the default &quot;is_friend&quot; access control. Optional.</dd> 
<dt>--family &lt;0|1&gt;</dt> 
<dd>Override the default &quot;is_family&quot; access control. Optional.</dd> 
<dt>--tag &lt;tag&gt;</dt> 
<dd>Images are tagged with &quot;tag&quot;. Multiple &quot;--tag&quot; options can be given, or you can just put them all into a single space-separated list. If you want to define a tag with spaces, the quotes have to be part of the tag itself. The following works in bash:  <pre>  flickr_upload --tag='&quot;tag one&quot;' --tag='&quot;tag two&quot;' image.jpg
    </pre> </dd> 
<dt>--reverse</dt> 
<dd>Reverse the list of supplied images. Useful when uploading contents of directory with sorted filenames. Following example will upload the last glob expanded file as first and vice versa. The last file will appear first in target photo stream.  <pre>  flickr_upload --reverse *.jpg
    </pre> </dd> 
<dt>--set &lt;NAME&gt;</dt> 
<dd>After successfully uploading all photos, create a new set named &quot;NAME&quot;, and add the photos into the set. One (random) photo will be the set's thumbnail.</dd> 
<dt>--option key=value</dt> 
<dd>Flickr periodically adds new features to the uploading API, and these are almost always implemented as new key/value pairs. Rather than waiting for a new Flickr::Upload release, you can specify any of the upload API's optional arguments using &quot;--option&quot;.  <pre>  flick_upload --option content_type=1 --tag='cats' two_cats.jpg
    </pre> <p>You may also use &quot;--option&quot; rather than flickr_upload's command-line options:</p>  <pre>  flickr_upload --option is_public=1 --option title='cats' two_cats.jpg
    </pre> <p>While Flickr may add new options at any time (see &lt;https://www.flickr.com/services/api/upload.api.html&gt; for the most up-to-date list), currently known options include:</p> </dd>
</dl> <dl> 
<dt>--option safety_level=&lt;1|2|3&gt;</dt> 
<dd>Override the default &quot;safety_level&quot; notation. Set to 1 for Safe, 2 for Moderate, or 3 for Restricted. Refer to &lt;https://www.flickr.com/help/filters/&gt;.</dd> 
<dt>--option content_type=&lt;1|2|3&gt;</dt> 
<dd>Override the default &quot;content_type&quot; notation. Set to 1 for Photo, 2 for Screenshot, or 3 for Art/Illustration. Refer to &lt;https://www.flickr.com/help/filters/&gt;.</dd> 
<dt>--option hidden=&lt;1|2&gt;</dt> 
<dd>Override the default &quot;hidden&quot; notation. Set to 1 to keep the photo in global search results, 2 to hide from public earches.</dd>
</dl> <p>Note that options unknown to Flickr will result in undefined behaviour.</p> <dl> 
<dt>--check</dt> 
<dd>Checks the authentication token via the flickr.auth.checkToken API call. This can be used to verify API keys and credentials without trying to upload an image. The output is the raw results of the API call.</dd> 
<dt>--progress, --no-progress</dt> 
<dd>Display a progress bar for each upload with Term::ProgressBar. That optional module will have to be installed on the system. <p>The default is not to display a progress bar. That can be changed in the configuration file:</p>  <pre>    echo progress=1 &gt;~/.flickrrc
    </pre> </dd> 
<dt>--report, --no-report</dt> 
<dd>Report the status of each upload ticket after uploading the batch via Flickr::Upload's check_upload method. On by default. Checking the status can be canceled by pressing ctrl-C. <p>The default is to display a report after each upload. That can be changed in the configuration file:</p>  <pre>    echo report=0 &gt;~/.flickrrc
    </pre> </dd> 
<dt>--key &lt;api_key&gt;</dt> 
 
<dt>--secret &lt;secret&gt;</dt> 
<dd>Your own API key and secret. This is useful if you want to use flickr_upload in auth mode as a token generator. You need both &quot;key&quot; and &quot;secret&quot;. Both &quot;key&quot; and &quot;secret&quot; can be placed in &quot;~/.flickrrc&quot;, allowing to mix flickr_upload with your own scripts using the same API key and authentication token. Getting your own API key and secret is encouraged if you're tying flickr_upload to some automated process. <p>Note that if you do get an authentication token against your own API key and secret, you'll need to specify the key and secret along with the token when uploading images. The default flickr_upload API key and token won't work in that case.</p> </dd> 
<dt>&lt;photos...&gt;</dt> 
<dd>List of photos to upload. Uploading stops as soon as a failure is detected during the upload. The script exit code will indicate the number of images on the command line that were not uploaded. For each uploaded image, a Flickr URL will be generated. flickr_upload uses asynchronous uploading so while the image is usually transferred fairly quickly, it might take a while before it's actually available to users. flickr_upload will wait around for that to complete, but be aware that delays of upwards of thirty minutes have (rarely) been know to occur.</dd>
</dl> <h2>EXAMPLES</h2>
<p>First, you need to get an authentication token. This is a requirement driven by how Flickr manages third-party applications:</p>

<pre>   cpb@earth:~$ flickr_upload --auth
        1. Enter the following URL into your browser
        https://www.flickr.com/services/auth?api_sig=&lt;...&gt;&amp;frob=&lt;...&gt;&amp;perms=write&amp;api_key=&lt;...&gt;
        2. Follow the instructions on the web page
        3. Hit &lt;Enter&gt; when finished.
        Your authentication token for this application is
        &lt;token&gt;
</pre>
<p>Unless you like typing long numbers on the command-line, you should keep the &quot;&lt;token&quot;&gt; somewhere handy, like a configuration file:</p>

<pre>   echo auth_token=&lt;token&gt; &gt;~/.flickrrc
</pre>
<p>Uploading a bunch of images is then as easy as:</p>

<pre>   flickr_upload --tag 'dog' 'kernel in a window.jpg' 'sad in sunbeam.jpg'
</pre> <h2>CONFIGURATION</h2>
<p>To avoid having to remember authentication tokens and such (or have them show up in the process table listings), default values will be read from &quot;$HOME/.flickrrc&quot; if it exists. Any field defined there can, of course, be overridden on the command line. For example:</p>

<pre>        # my config at $HOME/.flickrrc
        auth_token=334455
        is_public=0
        is_friend=1
        is_family=1
</pre>
<p>Note, however, that these defaults override the defaults you've assigned in your Flickr profile. You may want to do all that stuff in one place.</p> <h2>BUGS</h2>
<p>Error handling could be better.</p> <h2>AUTHORS</h2>
<p>Christophe Beauregard, cpb@cpan.org.</p>
<p>Ævar Arnfjörð Bjarmason, &lt;avar@cpan.org&gt;.</p> <h2>SEE ALSO</h2>
<p>flickr.com</p>
<p>Flickr::Upload</p>
<p>&lt;https://www.flickr.com/services/api/&gt;</p>
<p>&lt;https://www.flickr.com/help/filters/&gt;</p>
