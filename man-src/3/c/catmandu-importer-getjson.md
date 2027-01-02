---
title: "Catmandu::Importer::getJSON(3)"
name: "catmandu-importer-getjson"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-importer-getjson/"
description: "Catmandu::Importer::getJSON – load JSON-encoded data from a server using a GET HTTP request"
---

<p>Catmandu::Importer::getJSON – load JSON-encoded data from a server using a GET HTTP request</p> <h2>SYNOPSIS</h2>
<p>The following three examples are equivalent:</p><pre><code>    Catmandu::Importer::getJSON-&gt;new(
        file =&gt; \"http://example.org/alice.json\nhttp://example.org/bob.json"
    )-&gt;each(sub { my ($record) = @_; ... );
    Catmandu::Importer::getJSON-&gt;new(
        url  =&gt; "http://example.org",
        file =&gt; \"/alice.json\n/bob.json"
    )-&gt;each(sub { my ($record) = @_; ... );
    Catmandu::Importer::getJSON-&gt;new(
        url  =&gt; "http://example.org/{name}.json",
        file =&gt; \"{\"name\":\"alice\"}\n{\"name\":\"bob\"}"
    )-&gt;each(sub { my ($record) = @_; ... );</code></pre><p>For more convenience the catmandu command line client can be used:</p><pre><code>    echo http://example.org/alice.json | catmandu convert getJSON to YAML
    catmandu convert getJSON --from http://example.org/alice.json to YAML
    catmandu convert getJSON --dry 1 --url http://{domain}/robots.txt &lt; domains</code></pre><h2>DESCRIPTION</h2>
<p>This Catmandu::Importer performs a HTTP GET request to load JSON-encoded data from a server. The importer expects a line-separated input. Each line corresponds to a HTTP request that is mapped to a JSON-record on success. The following input formats are accepted:</p>
<dl> 
<dt>plain URL</dt> 
<dd>A line that starts with &quot;&quot;http://&quot;&quot; or &quot;&quot;https://&quot;&quot; is used as plain URL.</dd> 
<dt>URL path</dt> 
<dd>A line that starts with &quot;&quot;/&quot;&quot; is appended to the configured <b>url</b> parameter.</dd> 
<dt>variables</dt> 
<dd>A JSON object with variables to be used with an URL template or as HTTP query parameters. For instance the input line &quot;{&quot;name&quot;:&quot;Karl Marx&quot;}&quot; with URL &quot;http://api.lobid.org/person&quot; or the input line &quot;{&quot;entity&quot;:&quot;person&quot;,&quot;name&quot;:&quot;Karl Marx&quot;}&quot; with URL template &quot;http://api.lobid.org/{entity}{?id}{?name}{?q}&quot; are both expanded to &lt;http://api.lobid.org/person?name=Karl+Marx&gt;.</dd>
</dl>
<p>If the JSON data returned in a HTTP response is a JSON array, its elements are imported as multiple items. If a JSON object is returned, it is imported as one item.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>url</dt> 
<dd>An URI or an URI templates (URI::Template) as defined by RFC 6570 &lt;http://tools.ietf.org/html/rfc6570&gt; to load JSON from. If no <b>url</b> is configured, plain URLs must be provided as input or option &quot;from&quot; must be used instead.</dd> 
<dt>from</dt> 
<dd>A plain URL to load JSON without reading any input lines.</dd> 
<dt>timeout / agent / proxy / headers</dt> 
<dd>Optional HTTP client settings.</dd> 
<dt>client</dt> 
<dd>Instance of a Furl HTTP client to perform requests with.</dd> 
<dt>dry</dt> 
<dd>Don't do any HTTP requests but return URLs that data would be queried from.</dd> 
<dt>file / fh</dt> 
<dd>Input to read lines from (see Catmandu::Importer). Defaults to STDIN.</dd> 
<dt>fix</dt> 
<dd>An optional fix to be applied on every item (see Catmandu::Fix).</dd> 
<dt>wait</dt> 
<dd>Number of seconds to wait between requests.</dd> 
<dt>cache</dt> 
<dd>Cache JSON response of URLs to not request the same URL twice. HTTP error codes in the 4xx range (e.g. 404) are also cached but 5xx errors are not. <p>The value of this option can be any objects that implements method &quot;get&quot; and &quot;set&quot; (e.g. &quot;CHI&quot;), an existing directory for file caching, a true value to enable global in-memory-caching, or a false value to disable caching (default).</p> <p>File caching uses file names based on MD5 of an URL so for instance &quot;http://example.org/&quot; is cached as &quot;4389382917e51695b759543fdfd5f690.json&quot;.</p> </dd> 
<dt>warn</dt> 
<dd>Show error messages on the standard error.</dd>
</dl> <h2>METHODS</h2> <h3>time</h3>
<p>Returns the UNIX timestamp right before the last request. This can be used for instance to add timestamps or the measure how fast requests were responded.</p> <h3>construct_url( [ $base_url, ] $vars_url_or_path )</h3>
<p>Returns an URL given a hash reference with variables, a plain URL or an URL path. The optional first argument can be used to override option &quot;url&quot;.</p>

<pre>    $importer-&gt;construct_url( %query_vars )
    $importer-&gt;construct_url( $importer-&gt;url, %query_vars ) # equivalent
</pre> <h3>request($url)</h3>
<p>Perform a HTTP GET request of a given URL including logging, caching, request hook etc. Returns a hash/array reference or &quot;undef&quot;.</p> <h2>EXTENDING</h2>
<p>This importer provides two methods to filter requests and responses, respectively. See Catmandu::Importer::Wikidata for an example.</p> <h3>request_hook</h3>
<p>Gets a whitespace-trimmed input line and is expected to return an unblessed hash reference, an URL, or undef. Errors are catched and treated equal to undef.</p> <h3>response_hook</h3>
<p>Gets the queried response object and is expected to return an object.</p> <h2>LOGGING</h2>
<p>URLs are emitted before each request on DEBUG log level.</p> <h2>LIMITATIONS</h2>
<p>Future versions of this module may also support asynchronous HTTP fetching modules such as HTTP::Async, for retrieving multiple URLs at the same time.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Fix::get_json provides this importer as fix function.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright Jakob Voß, 2014-</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
