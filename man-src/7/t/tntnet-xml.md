---
title: "tntnet.xml(7)"
name: "tntnet-xml"
section: "7"
letter: "t"
url: "/docs/linux/man/7-tntnet-xml/"
description: "tntnet.xml – configuration file for tntnet(8)"
---

<p>tntnet.xml – configuration file for tntnet(8)</p>
 <h2>DESCRIPTION</h2>
<p>Tntnet is configured using a xml file. The name of the file is <i>tntnet.xml</i>. The root node of <i>tntnet.xml</i> should be <b>tntnet</b> while it is not checked. Most of the settings are just single values. They are described here in alphabetical order.</p>
 <h2>SETTINGS</h2>
<p>This section describes the variables, used by Tntnet (8).</p>

<p><b>&lt;accessLog&gt;</b><i>filename</i><b>&lt;/accessLog&gt;</b></p>

<p>Writes a log entry for each request in a common format. This format is <br/> compatible with most log file analyze systems for http servers.</p>

<p>The log file has the fields: <b>peer ip</b> - <b>username</b> [<b>time</b>] &quot;<b>http method</b> <br/> <b>query string</b> HTTP/<b>major version</b>.<b>minor version</b>&quot; <b>http return code</b> <br/> <b>content size</b> &quot;<b>referer</b>&quot; &quot;<b>user agent</b>&quot;</p>

<p>The <b>username</b>, <b>referer</b> and <b>user agent</b> may be '-' when the value is not <br/> available. Also the <b>content-size</b> can be empty in some cases.</p>

<p><i>Example</i></p>

 
<pre>&lt;accessLog&gt;/var/log/tntnet/access.log&lt;/accessLog
</pre> 
<p><b>&lt;bufferSize&gt;</b><i>bytes</i><b>&lt;/bufferSize&gt;</b></p>

<p>Specifies the number of bytes sent in a single system call. This does not <br/> limit anything in application level. It does not affect e.g. savepoints or <br/> exception handling. Component output is collected completely and then passed <br/> in chunks of <b>bufferSize</b> bytes to the operating system.</p>

<p>The default value is 16384.</p>

<p><b>&lt;compPath&gt;</b> [ <b>&lt;entry&gt;</b><i>path1</i><b>&lt;/entry&gt;</b> ] <b>&lt;/compPath&gt;</b></p>

<p><b>comppath</b> specifies, where tntnet should search for webapplications. Tntnet <br/> searches first in the current directory and then in each directory, you <br/> specify here, until a library is found. You can repeat the directive as many <br/> times as desired to add more entries. If it is not found, the next <br/> <b>mappings</b> entry is tried.</p>

<p><i>Example</i></p>

 
<pre>&lt;comppath&gt;
  &lt;entry&gt;/usr/local/lib/tntnet&lt;/entry&gt;
  &lt;entry&gt;/usr/local/share/tntnet&lt;/entry&gt;
&lt;/comppath&gt;
</pre> 
<p><b>&lt;chroot&gt;</b><i>directory</i><b>&lt;/chroot&gt;</b></p>

<p>Does a <a href="/docs/linux/man/2-chroot/">chroot</a>(2) system call on startup, which locks the process into the <br/> directory at system level.</p>

<p><i>Example</i></p>

 
<pre>&lt;chroot&gt;/var/tntnet&lt;/chroot&gt;
</pre> 
<p><b>&lt;daemon&gt;</b><i>0|1</i><b>&lt;/daemon&gt;</b></p>

<p>If this flag is set to 1, Tntnet forks at startup and terminates the <br/> parent process on successful initialization.</p>

<p><b>&lt;dir&gt;</b><i>directory</i><b>&lt;/dir&gt;</b></p>

<p>Changes the current working directory of the process on startup.</p>

<p><i>Example</i></p>

 
<pre>&lt;dir&gt;/var/tntnet&lt;/dir&gt;
</pre> 
<p><b>&lt;defaultContentType&gt;</b><i>contentType</i><b>&lt;/defaultContentType&gt;</b></p>

<p>Sets the content type header of the reply. The content type may be changed in <br/> the application using <b>reply.setContentType(&quot;something&quot;)</b>.</p>

<p>By default &quot;text/html; charset=UTF-8&quot; is set.</p>

<p><i>Example</i></p>

 
<pre>&lt;defaultContentType&gt;text/html; charset=ISO-8858-1&lt;/defaultContentType&gt;
</pre> 
<p><b>&lt;enableCompression&gt;</b><i>yes|no</i><b>&lt;/enableCompression&gt;</b></p>

<p>Specifies, if Tntnet should use gzip compression at http level. By default <br/> Tntnet use compression. A http client like a web browser can send a header <br/> &quot;Accept-Encoding&quot;, to tell Tntnet, that it would accept compressed data. <br/> Tntnet then can decide, if it use compression. When the body is complete, <br/> Tntnet tries to compress the body. If the data can be compressed by more than <br/> 10%, Tntnet sends this compressed data. With this flag, this feature can be <br/> turned off.</p>

<p>Compression slows down processing but reduces the network load. Normally the <br/> size of html pages can be compressed by about 70%, while Tntnet slows down by <br/> up to 30%.</p>

<p><i>Example</i></p>

 
<pre>&lt;enableCompression&gt;no&lt;/enableCompression&gt;
</pre> 
<p><b>&lt;environment&gt;</b> <b>&lt;name1&gt;</b><i>value1</i><b>&lt;/name1&gt;</b> <b>&lt;name2&gt;</b><i>value2</i><b>&lt;/name2&gt;</b> <b>&lt;/environment&gt;</b></p>

<p>Sets environment variables.</p>

<p><b>&lt;errorLog&gt;</b><i>filename</i><b>&lt;/errorLog&gt;</b></p>

<p>Redirects stderr to the specified file when tntnet runs as a daemon. If <br/> ErrorLog is not set stderr is redirected to /dev/null.</p>

<p><i>Example</i></p>

 
<pre>&lt;errorLog&gt;/var/log/tntnet/error.log&lt;/errorLog&gt;
</pre> 
<p><b>&lt;group&gt;</b><i>unix-group-id</i><b>&lt;/group&gt;</b></p>

<p>Changes the group under which tntnet runs.</p>

<p>The user is changes using the system call <a href="/docs/linux/man/2-setgid/">setgid</a>(2), which is only allowed, <br/> when tntnet starts as root user.</p>

<p><i>Example</i></p>

 
<pre>&lt;group&gt;tntnet-group&lt;/group&gt;
</pre> 
<p><b>&lt;keepAliveTimeout&gt;</b><i>milliseconds</i><b>&lt;/keepAliveTimeout&gt;</b></p>

<p>Sets the timeout for keep-alive requests.</p>

<p>Tntnet tries to do keep-alive-requests wherever possible. This has the effect, <br/> that tntnet can receive multiple requests within a single tcp connection. The <br/> connection times out after KeepAliveTimeout milliseconds. The timeout defaults <br/> to 15000ms.</p>

<p><i>Example</i></p>

 
<pre>&lt;keepAliveTimeout&gt;300000&lt;/keepAliveTimeout&gt;
</pre> 
<p><b>&lt;keepAliveMax&gt;</b><i>number</i><b>&lt;/keepAliveMax&gt;</b></p>

<p>Sets the maximum number of request per tcp connection. This defaults to 100.</p>

<p><i>Example</i></p>

 
<pre>&lt;keepAliveTimeout&gt;10&lt;/keepAliveTimeout&gt;
</pre> 
<p><b>&lt;listeners&gt;</b><i>listener definition</i><b>&lt;/listeners&gt;</b></p>

<p>Specifies, on which local interfaces tntnet waits for connections. There can <br/> be more than one Listen directives, in which case tntnet waits on every <br/> address.</p>

<p>See separate section <i>Listeners</i></p>

<p><b>&lt;logging&gt;</b><i>logger definition</i><b>&lt;/logging&gt;</b></p>

<p>Configures logging. See separate section <i>logging</i></p>

<p><b>&lt;listenRetry&gt;</b><i>number</i><b>&lt;/listenRetry&gt;</b></p>

<p>On startup Tntnet calls listen on the specified port. When the systemcall <br/> returns with an error, Tntnet tries again and fails after the specified number <br/> of attempts.</p>

<p>The default number is 5.</p>

<p><i>Example</i></p>

 
<pre>&lt;listenRetry&gt;10&lt;/listenRetry&gt;
</pre> 
<p><b>&lt;listenBacklog&gt;</b><i>number</i><b>&lt;/listenBacklog&gt;</b></p>

<p>The system call <a href="/docs/linux/man/3-listen/">listen</a>(3p) needs a parameter backlog, which specifies, how <br/> many pending connections the operating system should queue before it starts to <br/> ignore new request. The value is configurable here.</p>

<p>The default value is 16.</p>

<p><i>Example</i></p>

 
<pre>&lt;ListenBacklog&gt;64&lt;/ListenBacklog&gt;
</pre> 
<p><b>&lt;mappings&gt;</b><i>urlmappings</i><b>&lt;/mappings&gt;</b></p>

<p>This is the most important setting for tntnet. It specifies, which components <br/> schould be called on which urls.</p>

<p>For details see the section <i>URL MAPPING</i>.</p>

<p><b>&lt;maxUrlMapCache&gt;</b><i>number</i><b>&lt;/maxUrlMapCache&gt;</b></p>

<p>Mapping urls to components is done using regular expressions. Executing these <br/> expressions is quite expensive while the number of different urls is quite <br/> limited in typical web applications. Hence tntnet caches the results.</p>

<p>The caching algorithm is very simple. Tntnet just collects the results in a <br/> map. When the maximum size of the list is reached, it is cleared. This makes <br/> management of the cache very cheap.</p>

<p>This setting sets the maximum number of entries in the map.</p>

<p>If you see frequently a warning message, that the cache is cleared, you may <br/> consider increasing the size.</p>

<p>The default value is 8192.</p>

<p><i>Example</i></p>

 
<pre>&lt;maxUrlMapCache&gt;32768&lt;/maxUrlMapCache&gt;
</pre> 
<p><b>&lt;maxRequestSize&gt;</b><i>number</i><b>&lt;/maxRequestSize&gt;</b></p>

<p>This directive limits the size of the request. After <i>number</i> Bytes the <br/> connection is just closed. This prevents denial of service attacks through <br/> long requests. Every request is read into memory, so it must fit into it. <br/> Bear in mind, that if you use file upload fields a request might be larger <br/> than just a few bytes.</p>

<p>The value defaults to 0, which means, that there is no limit at all.</p>

<p><i>Example</i></p>

 
<pre>&lt;maxRequestSize&gt;65536&lt;/maxRequestSize&gt;
</pre> 
<p><b>&lt;maxRequestTime&gt;</b><i>seconds</i><b>&lt;/maxRequestTime&gt;</b></p>

<p>In daemon mode tntnet has a watchdog, which restarts tntnet when the maximum <br/> request time is exceeded. This happens, when a request is in a endless loop or <br/> otherwise hangs. Restarting tntnet looses all active sessions and the <br/> currently running requests. Therefore the timeout should be well long enough <br/> for the longes request.</p>

<p>The default value is 600 seconds, which is normally much longer than a http <br/> request should run. If the Timeout is set to 0, the watchdog is deactivated.</p>

<p><i>Example</i></p>

 
<pre>&lt;maxRequestTime&gt;1200&lt;/maxRequestTime&gt;
</pre> 
<p><b>&lt;minThreads&gt;</b><i>number</i><b>&lt;/minThreads&gt;</b></p>

<p>Tntnet uses a dynamic pool of worker threads, which wait for incoming <br/> requests. MinThreads specifies, how many worker threads there have to be. This <br/> defaults to 5.</p>

<p><i>Example</i></p>

 
<pre>&lt;minThreads&gt;10&lt;/minThreads&gt;
</pre> 
<p><b>&lt;minCompressSize&gt;</b><i>number</i><b>&lt;/minCompressSize&gt;</b></p>

<p>Http compression for replies smaller than this are not compressed at all.</p>

<p>The default value for this is 1024.</p>

<p><i>Example</i></p>

 
<pre>&lt;minCompressSize&gt;256&lt;/minCompressSize&gt;
</pre> 
<p><b>&lt;mimeDb&gt;</b><i>filename</i><b>&lt;/mimeDb&gt;</b></p>

<p>Specify filename for mime db. The default is /etc/mime.types.</p>

<p>The format of the file is just like this /etc/mime.types. A mime type is <br/> followed after white space by a list of file extensions delimited by white <br/> space.</p>

<p><b>&lt;maxThreads&gt;</b><i>number</i><b>&lt;/maxThreads&gt;</b></p>

<p>Tntnet uses a dynamic pool of worker threads, which wait for incoming <br/> requests. <b>maxThreads</b> limits the number of threads.</p>

<p>The default is 100.</p>

<p><i>Example</i></p>

 
<pre>&lt;maxThreads&gt;200&lt;/maxThreads&gt;
</pre> 
<p><b>&lt;pidfile&gt;</b><i>filename</i><b>&lt;/pidfile&gt;</b></p>

<p>When run in daemon mode, tntnet writes the process id of the monitor process <br/> to filename. When the monitor process is deactivated, the pid of the <br/> worker process is written. This ensures, that sending a sigkill to the the <br/> stored process id stops tntnet.</p>

<p><i>Example</i></p>

 
<pre>&lt;pidfile&gt;/var/run/tntnet.pid&lt;/pidfile&gt;
</pre> 
<p><b>&lt;queueSize&gt;</b><i>number</i><b>&lt;/queueSize&gt;</b></p>

<p>Tntnet has a request queue, where new requests wait for service. This sets a <br/> maximum size of this queue, after which new requests are not accepted.</p>

<p>The default value is 1000.</p>

<p><i>Example</i></p>

 
<pre>&lt;queueSize&gt;50&lt;/queueSize&gt;
</pre> 
<p><b>&lt;reuseAddress&gt;</b><i>0|1</i><b>&lt;/reuseAddress&gt;</b></p>

<p>The flag specifies whether the socket option SO_REUSEADDR should be set. <br/> When the entry is omitted the flag is set.</p>

<p><b>&lt;server&gt;</b><i>name</i><b>&lt;/server&gt;</b></p>

<p>Set the server response header. Tntnet sets the http header &quot;Server:&quot; to <br/> &quot;Tntnet/version&quot; by default. With this setting the header can be changed.</p>

<p><i>Example</i></p>

 
<pre>&lt;server&gt;Myserver version 1.2&lt;/server&gt;
</pre> 
<p><b>&lt;sessionTimeout&gt;</b><i>seconds</i><b>&lt;/sessionTimeout&gt;</b></p>

<p>This sets the number of seconds without requests after which a session is <br/> timed out.</p>

<p>The default value is 300 seconds.</p>

<p><i>Example</i></p>

 
<pre>&lt;sessionTimeout&gt;600&lt;/sessionTimeout&gt;
</pre> 
<p><b>&lt;socketReadTimeout&gt;</b><i>milliseconds</i><b>&lt;/socketReadTimeout&gt;</b></p>

<p>A worker thread waits for some milliseconds on incoming data. If there is no <br/> data, the job is put into a queue and another thread waits with <a href="/docs/linux/man/2-poll/">poll</a>(2) on <br/> incoming data on multiple sockets. The workerthreads are freed and they can <br/> respond to other requests quickly. The default value is 10 milliseconds, which <br/> is good for normal operation. A value of 0 results in non blocking read. If <br/> timeout is reached, this does not mean, that the socket is closed. A small <br/> timeout reduces contextswitches on slow connections.</p>

<p><i>Example</i></p>

 
<pre>&lt;socketReadTimeout&gt;0&lt;/socketReadTimeout&gt;
</pre> 
<p><b>&lt;socketWriteTimeout&gt;</b><i>milliseconds</i><b>&lt;/socketWriteTimeout&gt;</b></p>

<p>This defines the time, how long the workerthreads wait on write. If the <br/> timeout is exceeded, the socket is closed and the browser might not get all <br/> data. The default value is 10000 milliseconds.</p>

<p><i>Example</i></p>

 
<pre>&lt;socketWriteTimeout&gt;20000&lt;/socketWriteTimeout&gt;
</pre> 
<p><b>&lt;threadStartDelay&gt;</b><i>ms</i><b>&lt;/threadStartDelay&gt;</b></p>

<p>When additional worker threads are needed tntnet waits the number of <br/> milliseconds before it starts additional threads to prevent high load when <br/> starting many threads at once.</p>

<p>The default value is 10ms.</p>

<p><i>Example</i></p>

 
<pre>&lt;threadStartDelay&gt;1000&lt;/threadStartDelay&gt;
</pre> 
<p><b>&lt;user&gt;</b><i>username</i><b>&lt;/user&gt;</b></p>

<p>Changes the user under which tntnet answers requests.</p>

<p>The user is changes using the system call <a href="/docs/linux/man/2-setuid/">setuid</a>(2), which is only allowed, <br/> when tntnet starts as root user.</p>

<p><i>Example</i></p>

 
<pre>&lt;user&gt;www-data&lt;/user&gt;
</pre> 
<p><b>&lt;virtualhosts&gt; { &lt;virtualhost&gt; &lt;hostname&gt;</b><i>hostname-regex</i><b>&lt;/hostname&gt;</b><i>mappings</i><b>&lt;/virtualhost&gt; }&lt;/virtualhosts&gt;</b></p>

<p>Defines mappings for virtual hosts. These mappings are valid only when the <br/> host header matches the <i>hostname-regex</i>. See section <i>URL MAPPING</i> for <br/> details about how to define actual mappings</p>

<p>A <i>vhost</i> entry in the mappings should be empty since it is already specified <br/> for the whole group.</p>

<p>The mappings defined here are always matched before the mappings on the top <br/> level of the configuration.</p>

<p><i>Example</i></p>

 
<pre>&lt;virtualhosts&gt;
  &lt;virtualhost&gt;
    &lt;hostname&gt;www\.tntnet\.org&lt;/hostname&gt;
    &lt;mappings&gt;
      &lt;mapping&gt;
        &lt;url&gt;^/$&lt;/url&gt;
        &lt;target&gt;static@tntent&lt;/target&gt;
        &lt;pathinfo&gt;htdocs/index.html&lt;/pathinfo&gt;
      &lt;/mapping&gt;
      &lt;mapping&gt;
        &lt;url&gt;^/(.*)$&lt;/url&gt;
        &lt;target&gt;static@tntent&lt;/target&gt;
        &lt;pathinfo&gt;htdocs/$1&lt;/pathinfo&gt;
      &lt;/mapping&gt;
    &lt;/mappings&gt;
  &lt;/virtualhost&gt;
&lt;/virtualhosts&gt;
</pre>  <h2>URL MAPPING</h2>
<p>Tntnet is a web server, which receives http requests from a http client and answers them. A http request has a url and other attributes, which are used to decide, how the answer should look like. This is done my mapping urls to components.</p>

<p>A component is something, which generates a http reply. They are normally generated with the ecpp compiler <a href="/docs/linux/man/1-ecppc/">ecppc</a>(1). The ecppc compiler generated C++ classes with component names. The classes are compiled and linked into a shared library. Both the component name and the shared library name is needed to identify a component.</p>

<p>The component identifier is a string built from the component name, the @ character and the shared library name. A example is <b>myclass@myapplication</b>. This tells tntnet: load shared library <b>myapplication</b> and call the component with the name <b>myclass</b> in that library, which creates the reply to the request.</p>

<p>To tell tntnet, which component to call, url mappings must be configured.</p>

<p>Configuration is done in the xml section <b>&lt;mappings&gt;</b>. Multiple mappings can be configured there. A mapping has a condition and a target. Tntnet looks in the list of mappings for the first mapping, where the condition is met and uses that to call the component. The component may return either a reply - then the request is done or a special value <b>DECLINED</b>, which tells tntnet to continue in the list and look for the next mapping, where the condition is met.</p>

<p>The component, which returns <b>DECLINED</b> may already have generated part of the request. This is preserved for the next mapping. A common use case is to write a special component, which just checks the user name and password. If the user name and password is valid, <b>DECLINED</b> is returned and tntnet calls the next mapping where the condition is met.</p>

<p>Also when the condition is met, but the component could not be loaded, tntnet continues with the next mapping.</p>

<p>When the end of the list is reached and no mapping returned a http reply code, tntnet replies with http not found (404) error.</p>

<p>So how these mapping are specified then?</p>

<p>The mapping contains 3 kind of nodes:</p>

<p><b>conditions</b> <br/> Multiple conditions can be specified. All conditions must be met when the <br/> mapping is to be used.</p>

<p>The most important is <b>&lt;url&gt;</b>, which contains a extended regular expression <br/> (see <a href="/docs/linux/man/7-regex/">regex</a>(7) for details). This expression is checked against the url of the <br/> request. If the url tag is omitted, the mapping is used for every url.</p>

<p>The condition <b>&lt;vhost&gt;</b> specifies the virtual host, for which this mapping is <br/> valid. When this is specified, the mapping is only valid for requests, where <br/> the virtual host matches the setting. The value is also a extended regular <br/> expression. Note, that a dot matches any character in regular expressions, <br/> which may be irritating here. If you want to specify a mapping for the all <br/> hosts of the domain <b>tntnet.org</b>, you have to set <br/> <b>&lt;vhost&gt;tntnet\.org$&lt;/vhost&gt;</b>. Also the dollar sign at the end is important, <br/> since it matches the end of the string. Otherwise the mapping would be also <br/> valid for a virtual host like <b>tntnet.org.foo.com</b>, which may not be what you <br/> meant.</p>

<p>The condition <b>method</b> specifies the http method for which the mapping should <br/> be considered. Again a extended regular expression is used.</p>

<p>The condition <b>ssl</b> is a boolean value. The value should be 0 or 1. The <br/> setting checks, whether this mapping should be used depending on ssl. If the <br/> value is 1, the condition is met, when the request is sent via ssl. If the <br/> value is 0, the condition is met, when the request is sent without ssl.</p>

<p><b>target</b> <br/> The mapping node contains a node <b>&lt;target&gt;</b>, which contains the component name, <br/> which is to be called when the conditions are met.</p>

<p>The target may contain back references to the regular expression in the <br/> <b>&lt;url&gt;</b> condition. Parts of the regular expression may be in brackets. In the <br/> target $1 is replaced with the first bracketed expression, $2 with the second <br/> and so on.</p>

<p>This target node is mandatory.</p>

<p>Optionally there may be another node <b>&lt;httpreturn&gt;</b>, which specifies the <br/> default http return code of components. The component may return with the <br/> special constant DEFAULT, which instructs tntnet to return the default http <br/> return code for this mapping. The ecpp compiler generates components, which <br/> return exactly that value and the default value is HTTP_OK. The value of the <br/> node may be a numeric http return code or the word DECLINED, which instructs <br/> tntnet to continue with the next mapping.</p>

<p><b>parameters</b> <br/> When the condition is met, additional parameters may be passed to the called <br/> component. There are 2 nodes for this.</p>

<p>The node <b>&lt;pathinfo&gt;</b> can be requested in the component using <br/> <b>request.getPathInfo()</b>. If the node is not set, the url is set as path info.</p>

<p>The node <b>&lt;args&gt;</b> contains additional parameters, which can be passed to the <br/> component. The node can have any number of nodes with values. The tags are <br/> used as a parameter name and the content as the value. The method <br/> <b>request.getArg(</b><i>name</i><b>)</b> returns the value of the specified <i>name</i>. When the <br/> node is not set, the method returns a empty string. Optionally a different <br/> default value can be passed to the method as an additional parameter like <br/> <b>request.getArg(</b><i>name</i><b>,</b><i>defaultValue</i><b>)</b>.</p>

<p>For compatibility reasons with older tntnet <b>request.getArg</b> accepts a numeric <br/> argument. Previously the arguments did not have names but were accessed by <br/> index. To emulate this, <b>request.getArg</b> with a numeric argument translates <br/> the number into the name &quot;<b>arg</b><i>number</i>&quot;. So accessing <br/> <b>request.getArg(</b><i>2</i><b>)</b> returns the value of the argument with the name <br/> <b>arg2</b>. Accessing a numeric argument equal or greater than the number of <br/> arguments (the first is number 0) used to be not allowed. Now a empty string <br/> is returned.</p>

<p><i>Example</i></p>

 
<pre>&lt;mappings&gt;
  &lt;!-- map / to index@myapp --&gt;
  &lt;mapping&gt;
    &lt;target&gt;index@myapp&lt;/target&gt;
    &lt;url&gt;^/$&lt;/url&gt;
    &lt;pathinfo&gt;index.html&lt;/pathinfo&gt;
  &lt;/mapping&gt;
  &lt;!-- map /comp.* or /comp to comp@myapp --&gt;
  &lt;mapping&gt;
    &lt;target&gt;action@myapp&lt;/target&gt;
    &lt;url&gt;&lt;/url&gt;               &lt;!-- any url --&gt;
    &lt;method&gt;POST&lt;/method&gt;     &lt;!-- but only on method POST --&gt;
    &lt;vhost&gt;localhost&lt;/vhost&gt;  &lt;!-- and host header must be localhost --&gt;
    &lt;ssl&gt;1&lt;/ssl&gt;              &lt;!-- and ssl is enabled --&gt;
  &lt;/mapping&gt;
  &lt;mapping&gt;
    &lt;target&gt;$1@myapp&lt;/target&gt;
    &lt;url&gt;^/([^.]+)(\.(.+))?&lt;/url&gt;
    &lt;args&gt;
      &lt;extension&gt;$2&lt;/extension&gt;
    &lt;/args&gt;
  &lt;/mapping&gt;
&lt;/mappings&gt;
</pre>  <h2>LISTENERS</h2>
<p>The section <b>&lt;listeners&gt;</b> specifies the ip addresses and ports, where tntnet waits for incoming requests. Multiple listeners may be defined, when tntnet should listen on multiple ip addresses or ports.</p>

<p>Each listener is defined in a node <b>&lt;listener&gt;</b>. A listener must have a subnode <b>&lt;port&gt;</b>. The node <b>&lt;ip&gt;</b> may contain a ip address or hostname or may be left empty or even omitted. If the node is empty, any interface is used. The <b>&lt;port&gt;</b> must contain the numeric port number.</p>

<p>The ip address may be a IPv4 or IPv6 address.</p>

<p><i>Example</i></p>

 
<pre>&lt;listeners&gt;
  &lt;listener&gt;
    &lt;port&gt;80&lt;/port&gt;
  &lt;/listener&gt;
&lt;/listeners&gt;
</pre>  <h2>SSL</h2>
<p>Optionally a tag <b>&lt;certificate&gt;</b> may be added. This enables ssl on the interface and specifies the ssl host certificate for the interface.</p>

<p>The ssl key can be stored in a separate file. A tag <b>&lt;key&gt;</b> specifies, where to find it. It is really encouraged to do so and to remove group and other readability from the key file.</p>

<p><i>Example</i></p>

 
<pre>&lt;listeners&gt;
  &lt;listener&gt;
    &lt;port&gt;443&lt;/port&gt;
    &lt;!-- a certificate enables ssl --&gt;
    &lt;certificate&gt;tntnet.pem&lt;/certificate&gt;
    &lt;key&gt;tntnet.key&lt;/key&gt;
  &lt;/listener&gt;
&lt;/listeners&gt;
</pre> 
<p>Client certificates are supported. The tags <b>&lt;sslCa&gt;</b> and <b>&lt;sslVerifyLevel&gt;</b> can be added to specify the type of check. If <b>&lt;sslVerifyLevel&gt;</b> to <b>1</b>, a client certificate is requested but tntnet accepts, if the client sends no certificate. The application can check the certificate using <b>request.getSslCertificate()</b>. It returns a certificate object, which may be empty.</p>

<p>If <b>&lt;sslVerifyLevel&gt;</b> is <b>2</b>, a client certificate is mandatory. A connection without a certificate is not accepted.</p>

<p>In any case the client certificate is verified against the CA specified by <b>&lt;sslCa&gt;</b>.</p>

<p><i>Example</i></p>

 
<pre>&lt;listeners&gt;
  &lt;listener&gt;
    &lt;port&gt;443&lt;/port&gt;
    &lt;certificate&gt;tntnet.pem&lt;/certificate&gt;
    &lt;key&gt;tntnet.key&lt;/key&gt;
    &lt;sslVerifyLevel&gt;2&lt;/sslVerifyLevel&gt;
    &lt;sslCa&gt;myCa.pem&lt;/sslCa&gt;
  &lt;/listener&gt;
&lt;/listeners&gt;
</pre> 
<p>With this setting clients has to send a certificate signed by the CA <b>myCa.pem</b>.</p>
 <h2>LISTENER SETTINGS</h2>
<p>We summarize the settings for the listeners here.</p>

<p><b>&lt;ip&gt;</b><i>ip</i><b>&lt;/ip&gt;</b></p>

 
<pre>Optional setting for the ip address where tntnet should listen on.
</pre> 
<p><b>&lt;port&gt;</b><i>port</i><b>&lt;/port&gt;</b></p>

 
<pre>Mandatory setting on which tntnet should listen on.
</pre> 
<p><b>&lt;certificate&gt;</b><i>certificate</i><b>&lt;/certificate&gt;</b></p>

 
<pre>A certificate file, which contains the ssl server certificate for ssl.
</pre> 
<p><b>&lt;key&gt;</b><i>key</i><b>&lt;/key&gt;</b></p>

 
<pre>The private key for the server certificate. If the key is not specified,
tntnet expects the key in the certificate file.
</pre> 
<p><b>&lt;sslVerifyLevel&gt;</b><i>0|1|2</i><b>&lt;/sslVerifyLevel&gt;</b></p>

 
<pre>Enables client certificates. When set to 0, no client certificate is needed.
When set to 1 a client certificate is requested but optional. It is just
passed to the application when available.
When set to 2 a client certificate is requested and needed to connect.
</pre> 
<p><b>&lt;sslCa&gt;</b><i>CA-file</i><b>&lt;/sslCa&gt;</b></p>

 
<pre>The certificate authority the client certificate is checked against. Only
client certificates, which can be verified by this authority are accepted.
This settins is mandatory when `sslVerifyLevel` is set to 1 or 2.
</pre>  <h2>LOGGING</h2>
<p>Logging is configured in the <b>&lt;logging&gt;</b> section.</p>

<p>Every log output has a category and a level. Categories are hierarchical.</p>

<p>The configuration tells which category is output at which level and where the output is written to.</p>

<p>The main log levels are in decreasing severity <i>FATAL</i>, <i>ERROR</i>, <i>WARN</i>, <i>INFO</i>, <i>DEBUG</i>, <i>FINER</i>, <i>FINEST</i>. The severity <i>FINE</i> is the same as <i>DEBUG</i>. A special level is <i>TRACE</i>.</p>

<p>The settings are:</p>

<p><b>&lt;rootlogger&gt;</b><i>level</i><b>&lt;/rootlogger&gt;</b></p>

 
<pre>Sets the main level used, when nothing else is specified. The default is
_FATAL_.
</pre> 
<p><b>&lt;loggers&gt;</b><i>loggers</i><b>&lt;/loggers&gt;</b></p>

 
<pre>Specifies the log levels for a category. See separate section about
*loggers* for details.
</pre> 
<p><b>&lt;file&gt;</b><i>filename</i><b>&lt;/file&gt;</b></p>

 
<pre>Log output is written to file. Default is *stderr*.
</pre> 
<p><b>&lt;maxfilesize&gt;</b><i>size</i><b>&lt;/maxfilesize&gt;</b></p>

 
<pre>Specifies maximum _size_ of file. The size is a number in bytes or it can be
prepended by a unit of 'k', 'm' or 'g', which specified kilo, mega or
gigabytes. The unit is not case sensitive.
After reaching the size, a log message is written into the current file and
renamed by appending a '.0' to it. A new file is then created.
</pre> 
<p><b>&lt;maxbackupindex&gt;</b><i>number</i><b>&lt;/maxbackupindex&gt;</b></p>

 
<pre>If the *maxfilesize* was reached and there is already a file with a *.0*
extension it is renamed to .1. This happens up to the specified number. So
if *maxfilesize* is e.g. 4 the log files are rolled up to .4, so that 5
files are kept.
</pre> 
<p><b>&lt;logport&gt;</b><i>portnumber</i><b>&lt;/logport&gt;</b></p>

 
<pre>When a *portnumber* is specified and no *file* is specified (*file* has
higher priority), log messages are sent to the specified udp port.
</pre> 
<p><b>&lt;loghost&gt;</b><i>host</i><b>&lt;/loghost&gt;</b></p>

 
<pre>When *logport* and *loghost are set, the messages are sent to the host.
</pre> 
<p><b>&lt;broadcast&gt;</b><i>boolean</i><b>&lt;/broadcast&gt;</b></p>

 
<pre>When the host address is a network address, the *broadcast* flag must be
set. Then the messages are sent as broadcast udp messages to the network.
A boolean value is false when it is empty or starts with '0', 'f', 'F', 'n'
or 'N'.
</pre> 
<p><b>&lt;stdout&gt;</b><i>boolean</i><b>&lt;/stdout&gt;</b></p>

 
<pre>When no file or loghost is set output and this flag is set, the output is
written to *stdout*. The default is *stderr*.
A boolean value is false when it is empty or starts with '0', 'f', 'F', 'n'
or 'N'.
</pre>  <h3>loggers</h3>
<p>In the section <b>&lt;loggers&gt;</b> a list of <b>&lt;logger&gt;</b> is specified. A logger has this settings:</p>

<p><b>&lt;category&gt;</b><i>category</i><b>&lt;/category&gt;</b></p>

 
<pre>Specifies the category
</pre> 
<p><b>&lt;level&gt;</b><i>level</i><b>&lt;/level&gt;</b></p>

 
<pre>Specifies the level for this category.
The level can be one of the log levels _FATAL_, _ERROR_, _WARN_, _INFO_,
_DEBUG_, _FINE_, _FINER_ or _FINEST_. The all messages with a level of this
or higher are output. So e.g. setting _DEBUG_ outputs all messages from
_FATAL_ to _DEBUG_.
It is enough to specify the first character (except _FINE_, _FINER_ and
_FINEST_).
Setting _TRACE_ (or _T_) is like _DEBUG_ plus all _TRACE_ messages. _TRACE_
is special since it outputs a message when a the code is reached and a exit
message when the scope of the code is exited. Typically the _TRACE_ messages
are put at the start of functions so that the log shows when a function is
called and when it is exited.
Multiple log levels can be separated by '|'. In that case only those levels
are output. E.g. _WARN|DEBUG_ prints just warning and debug messages. When
just one level should be printed, it can be prepended by '|', so e.g.
_|ERROR_ prints just error messages.
Prepending a 'T' to the log level adds always traces. E.g. *TINFO* prints
info messages and above and traces. _TFINEST_ prints just everything.
</pre> 
<p>Note that all components has a automatic log category of <i>component.</i><i>name</i><i></i><i> set.</i></p>
 <h3>logger examples</h3> 
<pre>&lt;loggers&gt;
    &lt;logger&gt;
        &lt;category&gt;tntnet&lt;/category&gt;
        &lt;level&gt;DEBUG&lt;/level&gt;
    &lt;/logger&gt;
&lt;/loggers&gt;
</pre> 
<p>Prints much debug information when tntnet runs.</p>

 
<pre>&lt;loggers&gt;
    &lt;logger&gt;
        &lt;category&gt;tntnet.dispatcher&lt;/category&gt;
        &lt;level&gt;DEBUG&lt;/level&gt;
    &lt;/logger&gt;
    &lt;logger&gt;
        &lt;category&gt;component&lt;/category&gt;
        &lt;level&gt;TRACE&lt;/level&gt;
    &lt;/logger&gt;
&lt;/loggers&gt;
</pre> 
<p>Prints debug messages about the processing of url mappings and traces about called (ecpp-)components.</p>

<p>Other useful categories are <i>tntnet.messageheader</i>, which outputs debug messages for each header sent from the client or <i>tntnet.httpreply</i>, where we can see the reply headers.</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Tommi Mäkitalo ⟨tommi@tntnet.org⟩.</p>
 <h2>SEE ALSO</h2>
<p>tntnet (1)</p>
