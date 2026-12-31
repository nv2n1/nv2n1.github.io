---

title: "bugzilla(1)"
name: "bugzilla"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bugzilla/"
description: "bugzilla – command-line interface to Bugzilla over XML-RPC"
---

<p> bugzilla &#8211; command-line interface to Bugzilla over XML-RPC</p>
<h2>SYNOPSIS</h2>
<p> <code>bugzilla</code> [<i>options</i>] [<i>command</i>] [<i>command-options</i>]</p>
<h2>DESCRIPTION</h2>
<p> <code>bugzilla</code> is a command-line utility that allows access to the XML-RPC interface provided by Bugzilla. </p>
<p> <i>command</i> is one of:<br/>
 <i></i> * login &#8211; log into the given bugzilla instance<br/>
 <i></i> * new &#8211; create a new bug<br/>
 <i></i> * query &#8211; search for bugs matching given criteria<br/>
 <i></i> * modify &#8211; modify existing bugs<br/>
 <i></i> * attach &#8211; attach files to existing bugs, or get attachments<br/>
 <i></i> * info &#8211; get info about the given bugzilla instance</p>
<h2>GLOBAL OPTIONS</h2>
<dl>
<dt>--version</dt>
<dd> show program&#8217;s version number and exit</dd>
<dt>--help, -h</dt>
<dd> show this help message and exit</dd>
<dt>--bugzilla=BUGZILLA</dt>
<dd> bugzilla XMLRPC URI. default: <a rel="nofollow" href="https://bugzilla.redhat.com/xmlrpc.cgi">https://bugzilla.redhat.com/xmlrpc.cgi</a></dd>
<dt>--nosslverify</dt>
<dd> Don&#8217;t error on invalid bugzilla SSL certificate</dd>
<dt>--user=USER</dt>
<dd> Optional bugzilla login username</dd>
<dt>--password=PASSWORD</dt>
<dd> Optional bugzilla login password</dd>
<dt>--login</dt>
<dd> Run interactive &quot;login&quot; before performing the specified command.</dd>
<dt>--ensure-logged-in</dt>
<dd> Raise an error if we aren&#8217;t logged in to bugzilla. Consider using this if you are depending on cached credentials, to ensure that when they expire the tool errors, rather than subtly change output.</dd>
<dt>--no-cache-credentials</dt>
<dd> Don&#8217;t save any bugzilla cookies or tokens to disk, and don&#8217;t use any pre-existing credentials.</dd>
<dt>--cookiefile=COOKIEFILE</dt>
<dd> cookie file to use for bugzilla authentication</dd>
<dt>--tokenfile=TOKENFILE</dt>
<dd> token file to use for bugzilla authentication</dd>
<dt>--verbose</dt>
<dd> give more info about what&#8217;s going on</dd>
<dt>--debug</dt>
<dd> output bunches of debugging info</dd></dl>
<h2>&#8216;NEW&#8217; OPTIONS</h2>
<dl>
<dt>--product=PRODUCT, -p PRODUCT</dt>
<dd> REQUIRED: product name</dd>
<dt>--version=VERSION, -v VERSION</dt>
<dd> REQUIRED: product version</dd>
<dt>--component=COMPONENT, -c COMPONENT</dt>
<dd> REQUIRED: component name</dd>
<dt>--sub-component=SUB_COMPONENT</dt>
<dd> Optional sub component name</dd>
<dt>--short_desc=SUMMARY, --summary=SUMMARY, -s SUMMARY</dt>
<dd> REQUIRED: bug summary</dd>
<dt>--comment=DESCRIPTION, -l DESCRIPTION</dt>
<dd> initial bug comment</dd>
<dt>--os=OS, -o OS</dt>
<dd> Operating system</dd>
<dt>--arch=ARCH, -a ARCH</dt>
<dd> Arch this bug occurs on</dd>
<dt>--severity=SEVERITY</dt>
<dd> Bug severity</dd>
<dt>--priority=PRIORITY</dt>
<dd> Bug priority</dd>
<dt>--url=URL, -u URL</dt>
<dd> URL for further bug info</dd>
<dt>--cc=CC[, CC, &#8230;]</dt>
<dd> add emails to initial CC list</dd>
<dt>--blocked=BUGID[, BUGID, &#8230;]</dt>
<dd> add bug_ids blocked by this bug</dd>
<dt>--dependson=BUGID[, BUGID, &#8230;]</dt>
<dd> add bug_ids that this bug depends on</dd>
<dt>--groups=GROUP[, GROUP, &#8230;]</dt>
<dd> add groups to which bug is visible</dd>
<dt>--assigned_to=ASSIGNED_TO</dt>
<dd> Assign bugzilla to specified email address</dd>
<dt>--qa_contact=QA_CONTACT</dt>
<dd> Set QA contact to specified email address</dd>
<dt>--keywords=KEYWORD[, KEYWORD, &#8230;]</dt>
<dd> Set specified keywords on new bugzilla</dd>
<dt>--alias=ALIAS</dt>
<dd> An alias (name) for the bug (must be unique)</dd>
<dt>--field=FIELD=VALUE</dt>
<dd> Set a specified field. FIELD is expected to be the raw name used by the bugzilla instance. No safety checks are perfomed when using this option. </dd>
</dl>
<h2>OUTPUT FORMAT &#8216;NEW&#8217; OPTIONS</h2>
<dl>
<dt>--full, -f</dt>
<dd> output detailed bug info</dd>
<dt>--ids, -i</dt>
<dd> output only bug IDs</dd>
<dt>--extra, -e</dt>
<dd> output additional bug information (keywords, Whiteboards, etc.)</dd>
<dt>--oneline</dt>
<dd> one line summary of the bug (useful for scripts)</dd>
<dt>--raw</dt>
<dd> raw output of the bugzilla contents</dd>
<dt>--outputformat=OUTPUTFORMAT</dt>
<dd> Print output in the form given. You can use RPM-style tags that match bug fields, e.g.: &#8216;%{id}: %{summary}&#8217;. See the man page section &#8216;OUTPUT FORMAT&#8217; for more details.</dd></dl>
<h2>&#8216;QUERY&#8217; OPTIONS</h2>
<dl>
<dt>--bug_id=BUG_ID, -b BUG_ID</dt>
<dd> specify individual bugs by IDs, separated with commas</dd>
<dt>--product=PRODUCT, -p PRODUCT</dt>
<dd> product name, comma-separated (list with &#8216;bugzilla info --products&#8217;)</dd>
<dt>--version=VERSION, -v VERSION</dt>
<dd> product version, comma-separated</dd>
<dt>--component=COMPONENT, -c COMPONENT</dt>
<dd> component name(s), comma-separated (list with &#8216;bugzilla info --components PRODUCT&#8217;)</dd>
<dt>--sub-component=SUB_COMPONENT</dt>
<dd> Sub component. Can be specified multiple times</dd>
<dt>--components_file=COMPONENTS_FILE</dt>
<dd> list of component names from a file, one component per line (list with &#8216;bugzilla info -c PRODUCT&#8217;)</dd>
<dt>--long_desc=LONG_DESC, -l LONG_DESC</dt>
<dd> search inside bug comments</dd>
<dt>--target_milestone=TARGET_MILESTONE, -m TARGET_MILESTONE</dt>
<dd> search for a target milestone</dd>
<dt>--short_desc=SHORT_DESC, -s SHORT_DESC</dt>
<dd> search bug summaries</dd>
<dt>--bug_status=BUG_STATUS, -t BUG_STATUS</dt>
<dd> comma-separated list of bug statuses to accept [Default:all]</dd>
<dt>--bug_severity=BUG_SEVERITY, --severity=BUG_SEVERITY, -x BUG_SEVERITY</dt>
<dd> search severities, comma-separated</dd>
<dt>--priority=PRIORITY, -z PRIORITY</dt>
<dd> search priorities, comma-separated</dd>
<dt>--from-url=FROM_URL</dt>
<dd> Use the query given by a query.cgi URL. (Use quotes!)</dd>
<dt>--quicksearch=QUICKSEARCH</dt>
<dd> Search using bugzilla&#8217;s quicksearch functionality.</dd>
<dt>--savedsearch=SAVEDSEARCH</dt>
<dd> Name of a bugzilla saved search. If you don&#8217;t own this saved search, you must passed --savedsearch_sharer_id.</dd>
<dt>--savedsearch-sharer-id=SAVEDSEARCH_SHARER_ID</dt>
<dd> Owner ID of the --savedsearch. You can get this ID from the URL bugzilla generates when running the saved search from the web UI.</dd>
<dt>--field=FIELD=VALUE</dt>
<dd> Query a specified field. FIELD is expected to be the raw name used by the bugzilla instance. No safety checks are perfomed when using this option. </dd>
</dl>
<h2>EMAIL &#8216;QUERY&#8217; OPTIONS</h2>
<dl>
<dt>--emailtype=EMAILTYPE, -E EMAILTYPE</dt>
<dd> Email: specify searching option for emails, ie. substring, notsubstring, exact, &#8230; [Default: substring]</dd>
<dt>--cc=CC, -o CC</dt>
<dd> Email: search cc lists for given address</dd>
<dt>--reporter=REPORTER, -r REPORTER</dt>
<dd> Email: search reporter email for given address</dd>
<dt>--assigned_to=ASSIGNED_TO, -a ASSIGNED_TO</dt>
<dd> Email: search for bugs assigned to this address</dd>
<dt>--qa_contact=QA_CONTACT, -q QA_CONTACT</dt>
<dd> Email: search for bugs which have QA Contact assigned to this address </dd>
</dl>
<h2>STRING SEARCH &#8216;QUERY&#8217; OPTIONS</h2>
<dl>
<dt>--url=URL, -u URL</dt>
<dd> search keywords field for given url</dd>
<dt>--url_type=URL_TYPE, -U URL_TYPE</dt>
<dd> specify searching option for urls, ie. anywords, allwords, nowords</dd>
<dt>--keywords=KEYWORDS, -k KEYWORDS</dt>
<dd> search keywords field for specified words</dd>
<dt>--keywords_type=KEYWORDS_TYPE, -K KEYWORDS_TYPE</dt>
<dd> specify searching option for keywords, ie. anywords, allwords, nowords</dd>
<dt>--status_whiteboard=STATUS_WHITEBOARD, -w STATUS_WHITEBOARD</dt>
<dd> search Status Whiteboard field for specified words</dd>
<dt>--status_whiteboard_type=STATUS_WHITEBOARD_TYPE, -W STATUS_WHITEBOARD_TYPE</dt>
<dd> specify searching option for Status Whiteboard, ie. anywords, allwords, nowords</dd>
<dt>--tags=TAGS</dt>
<dd> Search bug &#8216;tags&#8217; field </dd>
</dl>
<h2>BOOLEAN &#8216;QUERY&#8217; OPTIONS</h2>
<dl>
<dt>--booleantype=BOOLEANTYPE, -B BOOLEANTYPE</dt>
<dd> specify searching option for booleans, ie. substring, notsubstring, exact, &#8230; [Default: substring]</dd>
<dt>--boolean_query=BOOLEAN_QUERY</dt>
<dd> Create your own query. Format: BooleanName-Condition-Parameter &amp;/| &#8230; . ie, keywords-substring-Partner &amp; keywords-notsubstring-OtherQA</dd>
<dt>--blocked=BLOCKED</dt>
<dd> Search for bugs that block this bug ID</dd>
<dt>--dependson=DEPENDSON</dt>
<dd> Search for bugs that depend on this bug ID</dd>
<dt>--flag=FLAG</dt>
<dd> Search for bugs that have certain flag states present. Ex --flags=dev_ack+</dd>
<dt>--qa_whiteboard=QA_WHITEBOARD</dt>
<dd> search for bugs that have certain QA Whiteboard text present</dd>
<dt>--devel_whiteboard=DEVEL_WHITEBOARD</dt>
<dd> search for bugs that have certain Devel Whiteboard text present</dd>
<dt>--alias=ALIAS</dt>
<dd> search for bugs that have the provided alias</dd>
<dt>--fixed_in=FIXED_IN</dt>
<dd> search Status Whiteboard field for specified words </dd>
</dl>
<h2>OUTPUT FORMAT &#8216;QUERY&#8217; OPTIONS</h2>
<dl>
<dt>--full, -f</dt>
<dd> output detailed bug info</dd>
<dt>--ids, -i</dt>
<dd> output only bug IDs</dd>
<dt>--extra, -e</dt>
<dd> output additional bug information (keywords, Whiteboards, etc.)</dd>
<dt>--oneline</dt>
<dd> one line summary of the bug (useful for scripts)</dd>
<dt>--raw</dt>
<dd> raw output of the bugzilla contents</dd>
<dt>--outputformat=OUTPUTFORMAT</dt>
<dd> Print output in the form given. You can use RPM-style tags that match bug fields, e.g.: &#8216;%{id}: %{summary}&#8217;. See the man page section &#8216;OUTPUT FORMAT&#8217; for more details.</dd></dl>
<h2>&#8216;MODIFY&#8217; OPTIONS</h2>
<dl>
<dt>--field=FIELD=VALUE</dt>
<dd> Modify a specified field. FIELD is expected to be the raw name used by the bugzilla instance. No safety checks are perfomed when using this option. </dd>
</dl>
<h2>BUG DETAILS</h2>
<dl>
<dt>--product=PRODUCT</dt>
<dd> Reassign bug to different product</dd>
<dt>--component=COMPONENT, -c COMPONENT</dt>
<dd> Reassign bug to different component</dd>
<dt>--sub-component=SUB_COMPONENT</dt>
<dd> Reassign bug to different sub-component (rhbz extension)</dd>
<dt>--version=VERSION, -v VERSION</dt>
<dd> Reassign bug to different version</dd>
<dt>--os=OS, -o OS</dt>
<dd> Change operating system this bug occurs on</dd>
<dt>--arch=ARCH, -a ARCH</dt>
<dd> Change arch this bug occurs on</dd>
<dt>--url=URL, -u URL</dt>
<dd> URL for further bug info</dd>
<dt>--alias=ALIAS</dt>
<dd> An alias (name) for the bug (must be unique) </dd>
</dl>
<h2>BUG STATUS &#8216;MODIFY&#8217; OPTIONS</h2>
<dl>
<dt>--status=STATUS, -s STATUS</dt>
<dd> Change status of bug</dd>
<dt>--close=RESOLUTION, -k RESOLUTION</dt>
<dd> Close with the given resolution</dd>
<dt>--dupeid=ORIGINAL, -d ORIGINAL</dt>
<dd> ID of original bug (implies -k DUPLICATE)</dd>
<dt>--fixed_in=VERSION, -F VERSION</dt>
<dd> &quot;Fixed in version&quot; field </dd>
</dl>
<h2>COMMENT &#8216;MODIFY&#8217; OPTIONS</h2>
<dl>
<dt>--comment=COMMENT, -l COMMENT</dt>
<dd> Add a comment</dd>
<dt>--private, -p</dt>
<dd> Mark new comment as private</dd>
<dt>--summary=SUMMARY</dt>
<dd> Change bug summary </dd>
</dl>
<h2>CONTACT &#8216;MODIFY&#8217; OPTIONS</h2>
<dl>
<dt>--assignee=ASSIGNEE</dt>
<dd> Assign bugzilla to assignee</dd>
<dt>--cc=EMAIL</dt>
<dd> Alter CC list. EMAIL appends, -EMAIL removes.</dd>
<dt>--qa_contact=QA_CONTACT</dt>
<dd> Change QA contact</dd>
<dt>--reset-assignee</dt>
<dd> Reset assignee to component default</dd>
<dt>--reset-qa-contact</dt>
<dd> Reset QA contact to component default</dd>
<dt>--groups=GROUP[, GROUP, &#8230;]</dt>
<dd> add groups to which bug is visible </dd>
</dl>
<h2>TRACKING &#8216;MODIFY&#8217; OPTIONS</h2>
<dl>
<dt>--flag=FLAG, -f FLAG</dt>
<dd> Update bugzilla flags with requested type, ie fedora-cvs?, or needinfoX to clear (Use a new option for each flag)</dd>
<dt>--severity=SEVERITY</dt>
<dd> Change bug severity</dd>
<dt>--priority=PRIORITY</dt>
<dd> Change bug priority</dd>
<dt>--target_milestone=TARGET_MILESTONE</dt>
<dd> Set target milestone</dd>
<dt>--target_release=TARGET_RELEASE</dt>
<dd> Set target release</dd>
<dt>--blocked=BUGID[, BUGID, &#8230;]</dt>
<dd> Add bug_ids blocked by this bug. BUGID appends, -BUGID removes, =BUGID overwrites</dd>
<dt>--dependson=BUGID[, BUGID, &#8230;]</dt>
<dd> Alter depends_on list. BUGID appends, -BUGID removes, =BUGID overwrites</dd>
<dt>--keywords=KEYWORD</dt>
<dd> Alter bug keywords list. KEYWORD appends, -KEYWORD removes, =KEYWORD overwrites</dd>
<dt>--whiteboard=TEXT</dt>
<dd> Alter status whiteboard text. TEXT appends, -TEXT removes, =TEXT overwrites</dd>
<dt>--devel_whiteboard=TEXT</dt>
<dd> Alter devel whiteboard text. TEXT appends, -TEXT removes, =TEXT overwrites</dd>
<dt>--internal_whiteboard=TEXT</dt>
<dd> Alter internal whiteboard text. TEXT appends, -TEXT removes, =TEXT overwrites</dd>
<dt>--qa_whiteboard=TEXT</dt>
<dd> Alter QA whiteboard. TEXT appends, -TEXT removes, =TEXT overwrites</dd>
<dt>--tags=TEXT</dt>
<dd> Alter bug &#8216;tags&#8217; fieldTEXT appends, -TEXT removes</dd></dl>
<h2>&#8216;ATTACH&#8217; OPTIONS</h2>
<dl>
<dt>--file=FILENAME, -f FILENAME</dt>
<dd> File to attach, or filename for data provided on stdin</dd>
<dt>--description=DESCRIPTION, -d DESCRIPTION</dt>
<dd> A short description of the file being attached</dd>
<dt>--type=MIMETYPE, -t MIMETYPE</dt>
<dd> Mime-type for the file being attached</dd>
<dt>--get=ATTACHID, -g ATTACHID</dt>
<dd> Download the attachment with the given ID</dd>
<dt>--getall=BUGID, --get-all=BUGID</dt>
<dd> Download all attachments on the given bug</dd></dl>
<h2>&#8216;INFO&#8217; OPTIONS</h2>
<dl>
<dt>--products, -p</dt>
<dd> Get a list of products</dd>
<dt>--components=PRODUCT, -c PRODUCT</dt>
<dd> List the components in the given product</dd>
<dt>--component_owners=PRODUCT, -o PRODUCT</dt>
<dd> List components (and their owners)</dd>
<dt>--versions=VERSION, -v VERSION</dt>
<dd> List the versions for the given product</dd></dl>
<h2>OUTPUT FORMAT</h2>
<p> The output of the bugzilla tool should NEVER BE PARSED unless you are using a custom --outputformat. For everything else, just don&#8217;t parse it, the formats are not stable and are subject to change. </p>
<p> --outputformat allows printing arbitrary bug data in a user preferred format. For example, to print a returned bug ID, component, and product, separated with ::, do: </p>
<p> --outputformat &quot;%{id}::%{component}::%{product}&quot; </p>
<p> The fields (like &#8216;id&#8217;, &#8216;component&#8217;, etc.) are the names of the values returned by bugzilla&#8217;s XMLRPC interface. To see a list of all fields, check the API documentation in the &#8216;SEE ALSO&#8217; section. Alternatively, run a &#8216;bugzilla --debug query &#8230;&#8217; and look at the key names returned in the query results. Also, in most cases, using the name of the associated command line switch should work, like --bug_status becomes %{bug_status}, etc. </p>
<h2>AUTHENTICATION COOKIES AND TOKENS</h2>
<p> Older bugzilla instances use cookie-based authentication, and bugzilla.redhat.com uses a non-cookie token system. </p>
<p> When you log into bugzilla with the &quot;login&quot; subcommand or the &quot;&#8211;login&quot; argument, we cache the cookie in ~/.bugzillacookies. If you are using bugzilla.redhat.com, we also cache the token in ~/.bugzillatoken. </p>
<p> To perform an authenticated bugzilla command on a new machine, run a one time &quot;bugzilla login&quot; to cache credentials before running the desired command. You can also run &quot;bugzilla --login&quot; and the login process will be initiated before invoking the command. </p>
<p> Additionally, the --no-cache-credentials option will tell the bugzilla tool to _not_ save any credentials to ~/.bugzillacookies or ~/.bugzillatoken. </p>
<h2>EXAMPLES</h2>
<dl>
<dd> bugzilla query --bug_id 62037 </dd>
<p> bugzilla query --version 15 --component python-bugzilla </p>
<p> # All boolean options can be formatted like this<br/>
 bugzilla query --blocked &quot;123456 | 224466&quot; </p>
<p> bugzilla login </p>
<p> bugzilla new -p Fedora -v rawhide -c python-bugzilla \<br/>
&nbsp;&nbsp;&nbsp;&#8211;summary&nbsp;&quot;python-bugzilla causes headaches&quot;&nbsp;\<br/>
&nbsp;&nbsp;&nbsp;&#8211;comment&nbsp;&quot;python-bugzilla made my brain hurt when I used it.&quot; </p>
<p> bugzilla attach --file ~/Pictures/cam1.jpg --desc &quot;me, in pain&quot; $BUGID </p>
<p> bugzilla attach --getall $BUGID </p>
<p> bugzilla modify --close NOTABUG --comment &quot;Actually, you&#8217;re hungover.&quot; $BUGID </p>
</dl>
<h2>EXIT STATUS</h2>
<p> <code>bugzilla</code> normally returns 0 if the requested command was successful. Otherwise, exit status is 1 if <code>bugzilla</code> is interrupted by the user (or a login attempt fails), 2 if a socket error occurs (e.g. TCP connection timeout), and 3 if the server returns an XML-RPC fault.</p>
<h2>BUGS</h2>
<p> Please report any bugs as github issues at<br/>
 <a rel="nofollow" href="https://github.com/python-bugzilla/python-bugzilla">https://github.com/python-bugzilla/python-bugzilla</a><br/>
 to the mailing list at<br/>
 <a rel="nofollow" href="https://fedorahosted.org/mailman/listinfo/python-bugzilla">https://fedorahosted.org/mailman/listinfo/python-bugzilla</a></p>
<h2>SEE ALSO</h2>
<pre>
<a rel="nofollow" href="http://www.bugzilla.org/docs/tip/en/html/api/Bugzilla/WebService/Bug.html">http://www.bugzilla.org/docs/tip/en/html/api/Bugzilla/WebService/Bug.html</a>
<a rel="nofollow" href="https://bugzilla.redhat.com/docs/en/html/api/Bugzilla/WebService/Bug.html">https://bugzilla.redhat.com/docs/en/html/api/Bugzilla/WebService/Bug.html</a>
</pre>
