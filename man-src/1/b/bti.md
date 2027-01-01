---

title: "bti(1)"
name: "bti"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bti/"
description: "bti – send a tweet to twitter.com from the command line"
---

<p>bti – send a tweet to twitter.com from the command line</p> <h2>SYNOPSIS</h2>
<pre><code>bti [--account account] [--password password] [--action action] [--user screenname] [--host HOST_NAME] [--proxy PROXY:PORT] [--logfile LOGFILE] [--config CONFIGFILE] [--replyto ID] [--retweet ID] [--page PAGENUMBER] [--bash] [--shrink-urls] [--debug] [--dry-run] [--verbose] [--version] [--help]</code></pre><h2>DESCRIPTION</h2>
<p>bti sends a tweet message to twitter.com.</p> <h2>OPTIONS</h2>
<p><b>--account account</b></p>
<p>Specify the twitter.com account name.</p>
<p><b>--password password</b></p>
<p>Specify the password of your twitter.com account.</p>
<p><b>--action action</b></p>
<p>Specify the action which you want to perform. Valid options are &quot;update&quot; to send a message, &quot;friends&quot; to see your friends timeline, &quot;public&quot; to track public timeline, &quot;replies&quot; to see replies to your messages, &quot;user&quot; to see a specific user's timeline and &quot;direct&quot; to send a direct message to a friend. Default is &quot;update&quot;.</p>
<p><b>--user screenname</b></p>
<p>Specify the user whose messages you want to see when the action is &quot;user&quot;, and the receiver of the direct message when the action is &quot;direct&quot; (the sender must be following the receiver).</p>
<p><b>--host HOST_NAME</b></p>
<p>Specify the host which you want to send your message to. Valid options are &quot;twitter&quot; to send to twitter.com.</p><p>If no host is specified, the default is to send to twitter.com.</p> <p><b>--proxy PROXY:PORT</b></p>
<p>Specify a http proxy value. This is not a required option, and only needed by systems that are behind a http proxy.</p><p>If --proxy is not specified but the environment variable 'http_proxy' is set the latter will be used.</p> <p><b>--logfile LOGFILE</b></p>
<p>Specify a logfile for bti to write status messages to. LOGFILE is in relation to the user's home directory, not an absolute path to a file.</p>
<p><b>--config CONFIGFILE</b></p>
<p>Specify a config file for bti to read from. By default, bti looks in the ~/.bti file for config values. This default location can be overridden by setting a specific file with this option.</p>
<p><b>--replyto ID</b></p>
<p>Status ID of a single post to which you want to create a threaded reply to.</p><p>For twitter, this is ignored unless the message starts with the @name of the owner of the post with the status ID.</p>
<p>For status.net, this can link any two messages into context with each other. Status.net will also link a message that contains an @name without this without regard to context.</p> <p><b>--retweet ID</b></p>
<p>Status ID of a single post which you want to retweet.</p>
<p><b>--shrink-urls</b></p>
<p>Scans the tweet text for valid URL patterns and passes each through the supplied bti-shrink-urls script. The script will pass the URL to a web service that shrinks the URLs, making it more suitable for micro-blogging.</p><p>The following URL shrinking services are available: http://2tu.us/ (default) and http://bit.ly / http://j.mp</p>
<p>See the documentation for bti-shrink-urls for the configuration options.</p> <p><b>--debug</b></p>
<p>Print a whole bunch of debugging messages to stdout.</p>
<p><b>--page PAGENUMBER</b></p>
<p>When the action is to retrieve updates, it usually retrieves only one page. If this option is used, the page number can be specified.</p>
<p><b>--dry-run</b></p>
<p>Performs all steps that would normally be done for a given action, but will not connect to the service to post or retrieve data.</p>
<p><b>--verbose</b></p>
<p>Verbose mode. Print status IDs and timestamps.</p>
<p><b>--bash</b></p>
<p>Add the working directory and a '$' in the tweet message to help specify it is coming from a command line. Don't put the working directory and the '$' in the tweet message.</p><p>This option implies <b>--background</b>.</p> <p><b>--background</b></p>
<p>Do not report back any errors that might have happened when sending the message, and send it in the background, returning immediately, allowing the user to continue on.</p>
<p><b>--version</b></p>
<p>Print version number.</p>
<p><b>--help</b></p>
<p>Print help text.</p> <h2>DESCRIPTION</h2>
<p>bti provides an easy way to send tweet messages direct from the command line or any script. It reads the message on standard input and uses the account and password settings either from the command line options, or from a config file, to send the message out.</p>
<p>Its primary focus is to allow you to log everything that you type into a bash shell, in a crazy, &quot;this is what I'm doing right now!&quot; type of way, letting the world follow along with you constant moving between directories and refreshing your email queue to see if there's anything interesting going on.</p>
<p>To hook bti up to your bash shell, export the following variable:</p>
<p>PROMPT_COMMAND='history 1 | sed -e &quot;s/^\s*[0-9]*\s*//&quot; | bti --bash'</p>
<p>This example assumes that you have the ~/.bti set up with your account and password information already in it, otherwise you can specify them as an option.</p> <h2>CONFIGURATION</h2>
<p>The account and password can be stored in a configuration file in the users home directory in a file named .bti. The structure of this file is as follows:</p>
<p><b>account</b></p>
<p>The twitter.com account name you wish to use to send this message with.</p>
<p><b>password</b></p>
<p>The twitter.com password for the account you wish to use to send this message with.</p>
<p><b>--action action</b></p>
<p>Specify the action which you want to perform. Valid options are &quot;update&quot; to send a message, &quot;friends&quot; to see your friends timeline, &quot;public&quot; to track public timeline, &quot;replies&quot; to see replies to your messages and &quot;user&quot; to see a specific user's timeline.</p>
<p><b>--user screenname</b></p>
<p>Specify the user you want to see his/her messages while the action is &quot;user&quot;.</p>
<p><b>host</b></p>
<p>The host you want to use to send the message to. Valid options is &quot;twitter&quot; or &quot;custom&quot; to specify your own server.</p>
<p><b>proxy</b></p>
<p>The http proxy needed to send data out to the Internet.</p>
<p><b>logfile</b></p>
<p>The logfile name for bti to write what happened to. This file is relative to the user's home directory. If this file is not specified here or on the command line, no logging will be written to the disk.</p>
<p><b>replyto</b></p>
<p>The status ID to which all notices will be linked to.</p><p>There is no sane reason for a need to have this set in a config file. One such reason is to have all your messages as children to a particular status.</p> <p><b>shrink-urls</b></p>
<p>Setting this variable to 'true' or 'yes' will enable the URL shrinking feature. This is equivalent to using the --shrink-urls option.</p>
<p><b>verbose</b></p>
<p>Setting this variable to 'true' or 'yes' will enable the verbose mode.</p>
<p>There is an example config file in /usr/share/doc/bti/examples/bti.example that shows the structure of the file.</p>
<p>Configuration options have the following priority:</p>

<p>command line option</p>

<p>config file option</p>

<p>environment variables</p>
<p>For example, command line options always override any config file option, or any environment variables. Unless a config file is specified by the command line. At that point, the new config file is read, and any previous options set by a command line option, would be overridden.</p> <h2>AUTHOR</h2>
<p>Written by Greg Kroah-Hartman &lt;&lt;greg@kroah.com&gt;&gt; and Amir Mohammad Saied &lt;&lt;amirsaied@gmail.com&gt;&gt;.</p>
