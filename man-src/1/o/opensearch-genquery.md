---
title: "opensearch-genquery(1)"
name: "opensearch-genquery"
section: "1"
letter: "o"
url: "/docs/linux/man/1-opensearch-genquery/"
description: "opensearch-genquery – Output the URL of a query generated from an OpenSearch Description"
---

<p>opensearch-genquery – Output the URL of a query generated from an OpenSearch Description</p> <h2>SYNOPSIS</h2>
<pre><code>opensearch-genquery [-q] [-H] [-A] [-R] [-c COUNT] [-i INDEX] [-p PAGENUM] [-l LANG] [-O ENC] [-I ENC] URL SEARCH TERMS...</code></pre><h2>DESCRIPTION</h2>
<p>Output the URL of a query generated from an OpenSearch Description file at <i>URL</i>, with the specified <i>SEARCH TERMS</i> and other options filled in.</p>
<p>If multiple search types are available, <b>-H</b>, <b>-A</b> and <b>-R</b> can be used to specify which type is wanted. For example, <b>-A -R</b> can be used to request an Atom response, or failing that fall back to RSS. By default the first URL found in the description file is used.</p>
<p>Not all web sites implement all (or any) of the optional OpenSearch parameters. When used with those sites, the corresponding options will be silently ignored.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-q</b></dt> 
<dd>Give no output on errors. In this case, consult the exit code to determine errors (See &quot;DIAGNOSTICS&quot;).</dd> 
<dt><b>-H</b></dt> 
<dd>Request HTML response.</dd> 
<dt><b>-A</b></dt> 
<dd>Request Atom response.</dd> 
<dt><b>-R</b></dt> 
<dd>Request RSS response. <p><b>-H</b>, <b>-A</b>, and <b>-R</b> can be combined to express response type priority and specify fallback types.</p> </dd> 
<dt><b>-c COUNT</b>, <b>--count=COUNT</b></dt> 
<dd>Request COUNT results. <p>OpenSearch parameter: <i>count</i>.</p> </dd> 
<dt><b>-i INDEX</b>, <b>--startindex=INDEX</b></dt> 
<dd>Request results start at offset NUM. <p>OpenSearch parameter: <i>startIndex</i>.</p> </dd> 
<dt><b>-p PAGENUM</b>, <b>--startpage=PAGENUM</b></dt> 
<dd>Request results page PAGENUM. <p>OpenSearch parameter: <i>pageIndex</i>.</p> </dd> 
<dt><b>-l LANG</b>, <b>--language=LANG</b></dt> 
<dd>Request results in LANG. LANG should be a 2-letter ISO country code (e.g. <b>en</b> or <b>de</b>). <p>OpenSearch parameter: <i>language</i>.</p> </dd> 
<dt><b>-O ENC</b>, <b>--outputencoding=ENC</b></dt> 
<dd>Request results encoded in ENC (default: UTF-8). <p>OpenSearch parameter: <i>outputEncoding</i>.</p> </dd> 
<dt><b>-I ENC</b>, <b>--inputencoding=ENC</b></dt> 
<dd>Specify search terms are encoded in ENC (default: UTF-8). <p>OpenSearch parameter: <i>inputEncoding</i>.</p> </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show a short help message.</dd> 
<dt><b>--</b></dt> 
<dd>End of options.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>The exit code can be consulted to determine errors, as follows:</p>
<dl> 
<dt><b>0</b> - Success.</dt> 
 
<dt><b>1</b> - Error fetching OpenSearch Description URL.</dt> 
 
<dt><b>2</b> - Error parsing OpenSearch Description.</dt> 
 
<dt><b>3</b> - No matching search type found.</dt> 
 
<dt><b>4</b> - Cannot find perl module WWW::OpenSearch.</dt> 
 
<dt><b>5</b> - Unhandled error from WWW::OpenSearch.</dt> 

</dl> <h2>DEPENDENCIES</h2>
<p>Requires the module WWW::OpenSearch (Debian package libwww-opensearch-perl).</p> <h2>BUGS</h2>
<p>Only supports GET queries.</p>
<p>Please report any bugs found to ianb@erislabs.net</p> <h2>SEE ALSO</h2>
<p><b>opensearch</b>(1), <b>opensearch-discover</b>(1), <b><a href="/docs/linux/man/1-surfraw/">surfraw</a></b>(1), <b>WWW::OpenSearch</b>(3pm), &lt;http://www.opensearch.org/&gt;</p> <h2>AUTHOR</h2>
<p>Ian Beckwith &lt;ianb@erislabs.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2006 Ian Beckwith &lt;ianb@erislabs.net&gt;</p>
<p>Licensed under the same terms as surfraw.</p>
