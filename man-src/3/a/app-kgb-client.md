---
title: "App::KGB::Client(3)"
name: "app-kgb-client"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-kgb-client/"
description: "App::KGB::Client – relay commits to KGB servers"
---

<p>App::KGB::Client – relay commits to KGB servers</p> <h2>SYNOPSIS</h2>
<pre><code>    use App::KGB::Client;
    my $client = App::KGB::Client( &lt;parameters&gt; );
    $client-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p><b>App::KGB::Client</b> is the backend behind <b><a href="/docs/linux/man/1-kgb-client/">kgb-client</a></b>(1). It handles the repository-independent parts of sending the notifications to the KGB server, <b><a href="/docs/linux/man/1-kgb-bot/">kgb-bot</a></b>(1). Details about extracting change from commits, branches and modules is done by sub-classes specific to the version control system in use.</p> <h2>CONFIGURATION</h2>
<p>The following parameters are accepted in the constructor:</p>
<dl> 
<dt><b>repo_id</b> <i>repository name</i></dt> 
<dd>Short repository identifier. Will be used for identifying the repository to the KGB daemon, which will also use this for IRC notifications. <b>Mandatory</b>.</dd> 
<dt><b>uri</b> <i>URI</i></dt> 
<dd>URI of the KGB server. Something like &quot;http://some.server:port&quot;. <b>Mandatory</b> either as a top-level parameter or as a sub-parameter of <b>servers</b> array.</dd> 
<dt><b>proxy</b> <i>URI</i></dt> 
<dd>URI of the SOAP proxy. If not given, it is the value of the <b>uri</b> option, with &quot;?session=KGB&quot; added.</dd> 
<dt><b>password</b> <i>password</i></dt> 
<dd>Password for authentication to the KGB server. <b>Mandatory</b> either as a top-level parameter or as a sub-parameter of <b>servers</b> array.</dd> 
<dt><b>timeout</b> <i>seconds</i></dt> 
<dd>Timeout for server communication. Default is 15 seconds, as we want instant IRC and commit response.</dd> 
<dt><b>servers</b></dt> 
<dd>An array of servers, each an instance of App::KGB::Client::ServerRef class. <p>When several servers are configured, the list is shuffled and then the servers are tried one after another until a successful request is done, or the list is exhausted, in which case an exception is thrown.</p> <p>When shuffling, preference is added to the last server used by the client, or by other clients (given &quot;status_dir&quot; is configured).</p> </dd> 
<dt><b>batch_messages</b></dt> 
<dd>If true, the notifications are sent as a batch in one request to the server. Useful with VCS that send many changes a time (e.g. Git). <p>Defaults to false, but will be changed later after some grace period for server upgrade.</p> </dd> 
<dt><b>br_mod_re</b></dt> 
<dd>A list of regular expressions (simple strings, not qr objects) that serve for detection of branch and module of commits. Each item from the list is tried in turn, until an item is found that matches all the paths that were modified by the commit. Regular expressions must have two captures: the first one giving the branch name, and the second one giving the module name. <p>All the paths that were modified by the commit must resolve to the same branch and module in order for the branch and module to be transmitted to the KGB server.</p>  <pre>    Example: ^/(trunk)/([^/]+)/
             # /trunk/module/file
             ^/branches/([^/]+)/([^/]+)/
             # /branches/test/module/file
    </pre> </dd> 
<dt><b>mod_br_re</b></dt> 
<dd>Same as <b>br_mod_re</b>, but captures module name first and branch name second.  <pre>    Example: ^/branches/([^/]+)/([^/]+)/
             # /branches/test/module/file
    </pre> </dd> 
<dt><b>ignore_branch</b></dt> 
<dd>When most of the development is in one branch, transmitting it to the KGB server and seeing it on IRC all the time can be annoying. Therefore, if you define <b>ignore_branch</b>, and a given commit is in a branch with that name, the branch name is not transmitted to the server. Module name is still transmitted.</dd> 
<dt><b>module</b></dt> 
<dd>Forces explicit module name, overriding the branch and module detection. Useful in Git-hosted sub-projects that want to share single configuration file, but still want module indication in notifications.</dd> 
<dt><b>single_line_commits</b> <i>off|forced|auto</i></dt> 
<dd>Request different modes of commit message processing:</dd>
</dl> <dl> 
<dt><i>off</i></dt> 
<dd>No processing is done. The commit message is printed as was given, with each line in a separate IRC message, blank lines omitted. This is the only possible behaviour in versions before 1.14.</dd> 
<dt><i>forced</i></dt> 
<dd>Only the first line is sent to IRC, regardless of whether it is followed by a blank line or not.</dd> 
<dt><i>auto</i></dt> 
<dd>If the first line is followed by an empty line, only the first line is sent to IRC and the rest is ignored. This is the default since version 1.14.</dd>
</dl> 
<dl> 
<dt><b>use_irc_notices</b></dt> 
<dd>If true signals the server that it should use IRC notices instead of regular messages. Use this if regular messages are too distracting for your channel.</dd> 
<dt><b>use_color</b></dt> 
<dd>If true (the default) signals the server that it should use colors for commit notifications.</dd> 
<dt><b>status_dir</b></dt> 
<dd>Specifies a directory to store information about the last server contacted successfully. The client would touch files in that directory after successful completion of a notification with remote server. <p>Later, when asked to do another notification, the client would start from the most recently contacted server. If that was contacted too far in the past, the information in the directory is ignored and a random server is picked, as usual.</p> </dd> 
<dt><b>verbose</b></dt> 
<dd>Print diagnostic information.</dd> 
<dt><b>protocol</b> <i>version</i></dt> 
<dd>Use specified protocol version. If &quot;auto&quot; (the default), the version of the protocol 2, unless <b>web_link</b> is also given, in which case protocol version 3 is default;</dd> 
<dt><b>web_link</b> <i>template</i></dt> 
<dd>A web link template to be sent to the server. The following items are expanded:</dd>
</dl> <dl> 
<dt>${branch}</dt> 
 
<dt>${module}</dt> 
 
<dt>${commit}</dt> 
 
<dt>${project}</dt> 

</dl> 
<dl> 
<dt><b>short_url_service</b> <i>service</i></dt> 
<dd>A WWW::Shorten service to use for shortening the <b>web_link</b>. See WWW::Shorten for the list of supported services.</dd> 
<dt><b>msg_template</b> <i>string</i></dt> 
<dd>Provides a way to customize the notifications' appearance on IRC. When present, all message construction is done on the client and the prepared messages (possibly with colors etc) are sent to the server for relaying to IRC. <p>The following special items are recognized and replaced with the respective commit elements.</p> </dd>
</dl> <dl> 
<dt>${project_id}</dt> 
<dd>The ID of the project.</dd> 
<dt>${author_login}</dt> 
<dd>The login of the author (e.g. &quot;joe&quot;).</dd> 
<dt>${author_name}</dt> 
<dd>The name of the commit author (e.g. &quot;Joe Random&quot;)</dd> 
<dt>${author_via}</dt> 
<dd>The name of the commit author, plus the name of the committer if that is different (e.g. &quot;Joe Random&quot; or &quot;Joe Random (via Max Random)&quot;)</dd> 
<dt>${branch}</dt> 
<dd>The branch of the commit.</dd> 
<dt>${module}</dt> 
<dd>The module of the commit.</dd> 
<dt>${commit}</dt>
<dt>${revision}</dt> 
<dd>The ID of the commit.</dd> 
<dt>${path}</dt> 
<dd>The changed path(s).</dd> 
<dt>${log}</dt> 
<dd>The log message of the commit.</dd> 
<dt>${web}</dt> 
<dd>The web link associated with the commit. Replaced with the empty string unless the <b>web_link</b> option is also given.</dd>
</dl> 
<dl> 
<dt><b>style</b> <i>hash reference</i></dt> 
<dd>Provides a color map for different parts of the message. The following keys are supported. Defaults are used when keys are missing in the hash. <b>use_color</b> must be true for this to have any effect. Used only when <b>msg_template</b> is also given.</dd>
</dl> <dl> 
<dt>revision</dt>
<dt>commit_id</dt> 
<dd>Commit ID. Default: none.</dd> 
<dt>path</dt> 
<dd>Changed path. Default: teal. <p>Depending on the action performed to the path, additional coloring is made:</p> </dd>
</dl> <dl> 
<dt>addition</dt> 
<dd>Used for added paths. Default: green.</dd> 
<dt>modification</dt> 
<dd>Used for modified paths. Default: teal.</dd> 
<dt>deletion</dt> 
<dd>Used for deleted paths. Default: bold red.</dd> 
<dt>replacement Used for replaced paths (a Subversion concept). Default: brown.</dt> 
 
<dt>prop_change</dt> 
<dd>Used for paths with changed properties (a Subversion concept), combined with other colors depending on the action -- addition, modification or replacement. Default: underline.</dd>
</dl> 
<dl> 
<dt>author</dt> 
<dd>Commit author. Default: green.</dd> 
<dt>branch</dt> 
<dd>Commit branch. Default: brown.</dd> 
<dt>module</dt> 
<dd>Project module. Default: purple.</dd> 
<dt>web</dt> 
<dd>URL to commit information. Default: silver.</dd> 
<dt>separator</dt> 
<dd>The separator before the commit log. Default: none.</dd>
</dl>  <h2>CONSTRUCTOR</h2> <h3>new ( { <i>initial values</i> } )</h3>
<p>Standard constructor with initial values in a hashref.</p>

<pre>    my $c = App::KGB::Client-&gt;new(
        {   repo_id =&gt; 'my-repo',
            servers =&gt; \@servers,
            ...
        }
    );
</pre>
<p>See above.</p> <h2>METHODS</h2>
<dl> 
<dt>detect_branch_and_module ( $changes )</dt> 
<dd>Given a set of changes (an arrayref of App::KGB::Change objects), runs all the regular expressions as listed in <b>br_mod_re</b> and <b>mod_br_re</b> and if a regular expression that matches all the changed paths and returns the branch and module.  <pre>    ( $branch, $module ) = $client-&gt;detect_branch_and_module($changes);
    </pre> </dd> 
<dt>shuffle_servers</dt> 
<dd>Returns a shuffled variant of &quot;$self-&gt;servers&quot;. It considers the last successfully used server by this client instance and puts it first. If there is no such server, it considers the state in &quot;status_dir&quot; and picks the last server noted there, if it was used in the last 5 minutes.</dd> 
<dt>expand_link ($string, \%data)</dt> 
<dd>Expands items in the form <i>${item}</i> in <i>$string</i><i></i>, using the data in the supplied hash reference. <p>Passing</p>  <pre> &quot;http://git/${module}.git?commit=${commit}&quot;,
 { module =&gt; 'dh-make-perl', commit =&gt; '225ceca' }
    </pre> <p>would result in &quot;http://git/dh-make-perl.git?commit=225ceca&quot;.</p> </dd> 
<dt>shorten_url (url)</dt> 
<dd>Uses the configured <i>short_url_service</i> to shorten the given URL. If no shortening service is configured, the original URL is returned.</dd> 
<dt>note_last_server($srv)</dt> 
<dd>If &quot;status_dir&quot; is configured, notes $srv as the last used server to be used in subsequent requests.</dd> 
<dt>init_painter</dt> 
<dd>Creates an internal instance of App::KGB::Painter used to color message elements. <p>Does nothing if <i>use_color</i> is false or if painter has been already created.</p> </dd> 
<dt>colorize <i>category</i> =&gt; <i>text</i></dt> 
<dd>Returns a colored version of <i>text</i>. If there is no painter, returns just <i>text</i>.</dd> 
<dt>colorize_change <i>change</i></dt> 
<dd>returns a colorized string representing a single change</dd> 
<dt>colorize_changes \@changes</dt> 
<dd>returns a colorized string of all commit's changes</dd> 
<dt>format_message $template %details</dt> 
<dd>Returns a formatted message, ready to be sent to the servers. The message is formatted according to the <b>message_format</b> configuration parameter, honouring <b>colors</b> and <b>use_color</b>.</dd> 
<dt>process_commit ($commit)</dt> 
<dd>Processes a single commit, returning something for sending to the remote server. <i>Something</i> is either a reference to array of arguments to be passed to App::KGB::ServerRef's send_changes method, or, in message-relay mode, a plain scalar string representing the commit. <p>If $commit is a plain scalar (not a reference), then it is assumed to be an already processed string and is returned directly.</p> </dd> 
<dt>process</dt> 
<dd>The main processing method. Calls <b>describe_commit</b> and while it returns true values, gives them to <b>process_commit</b> and send the result to the server. <p>If <b>batch_messages</b> flag is true, relays accumulated messages after processing.</p> </dd> 
<dt>send_changes \@args</dt> 
<dd>Tries to send the changes described in the given array reference to all configured servers.</dd> 
<dt>relay_message <i>message</i></dt> 
<dd>Send a simple message to servers for relaying. Implements the --relay-msg command line option.</dd>
</dl> <h2>PROVIDING REPOSITORY-SPECIFIC FUNCTIONALITY</h2>
<p>App::KGB::Client is a generic class providing repository-agnostic functionality. All repository-specific methods are to be provided by classes, inheriting from App::KGB::Client. See App::KGB::Client::Subversion and App::KGB::Client::Git.</p>
<p>Repository classes must provide the following method:</p>
<dl> 
<dt><b>dsescribe_commit</b></dt> 
<dd>This method returns an App::KGB::Commit object that represents a single commit of the repository. <p><b>describe_commit</b> is called several times, until it returns &quot;undef&quot;. The idea is that a single App::KGB::Client run can be used to process several commits (for example if the repository is <b><a href="/docs/linux/man/1-git/">git</a></b>(1)). If this is the case each call to <b>describe_commit</b> shall return information about the next commit in the series. For <b><a href="/docs/linux/man/1-svn/">svn</a></b>(1), this module is expected to return only one commit, subsequent calls shall return &quot;undef&quot;.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>App::KGB::Client::Subversion</dt> 
 
<dt>App::KGB::Client::Git</dt> 

</dl>
