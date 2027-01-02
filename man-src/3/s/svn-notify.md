---
title: "SVN::Notify(3)"
name: "svn-notify"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svn-notify/"
description: "SVN::Notify – Subversion activity notification"
---

<p>SVN::Notify - Subversion activity notification</p> <h2>Synopsis</h2>
<p>Use svnnotify in post-commit:</p><pre><code>  svnnotify --repos-path "$1" --revision "$2" \
    --to developers@example.com [options]
  svnnotify --repos-path "$1" --revision "$2" \
    --to-cx-regex i10n@example.com=I10N [options]</code></pre><p>Use the class in a custom script:</p><pre><code>  use SVN::Notify;
  my $notifier = SVN::Notify-&gt;new(%params);
  $notifier-&gt;prepare;
  $notifier-&gt;execute;</code></pre><h2>Description</h2>
<p>This class may be used for sending email messages for Subversion repository activity. There are a number of different modes supported, and SVN::Notify is fully subclassable, to add new functionality, and offers comprehensive content filtering to easily modify the format of its messages. By default, A list of all the files affected by the commit will be assembled and listed in a single message. An additional option allows diffs to be calculated for the changes and either appended to the message or added as an attachment. See the &quot;with_diff&quot; and &quot;attach_diff&quot; options below.</p> <h2>Usage</h2>
<p>To use SVN::Notify, simply add a call to <i>svnnotify</i> to your Subversion repository's <i>post-commit</i> script. This script lives in the <i>hooks</i> directory at the root of the repository directory; consult the documentation in <i>post-commit.tmpl</i> for details. Make sure that you specify the complete path to <i>svnnotify</i>, as well as to <i>svnlook</i> and <i>sendmail</i> in the options passed to <i>svnnotify</i> so that everything executes properly. And if you specify any string options, be sure that they are in the encoding specified by the &quot;--encoding&quot; option, or UTF-8 if you have not specified &quot;--encoding&quot;.</p> <h3>Windows Usage</h3>
<p>To get SVN::Notify to work properly in a <i>post-commit</i> script, you must set the following environment variables, as they will likely not be present inside Apache:</p>
<dl> 
<dt>PATH=C:\perl\bin</dt> 
 
<dt>OS=Windows_NT</dt> 
 
<dt>SystemRoot=C:\WINDOWS</dt> 

</dl>
<p>See Windows Subversion + Apache + TortoiseSVN + SVN::Notify HOWTO &lt;http://svn.haxx.se/users/archive-2006-05/0593.shtml&gt; for more detailed information on getting SVN::Notify running on Windows. If you have issues with asynchronous execution, try using <i>HookStart.exe</i> &lt;http://www.koders.com/csharp/fidE2724F44EF2D47F1C0FE76C538006435FA20051D.aspx&gt; to run <i>svnnotify</i>.</p> <h2>Class Interface</h2> <h3>Constructor</h3>
<p><i>new</i></p>

<pre>  my $notifier = SVN::Notify-&gt;new(%params);
</pre>
<p>Constructs and returns a new SVN::Notify object. This object is a handle on the whole process of collecting meta data and content for the commit email and then sending it. As such, it takes a number of parameters to affect that process.</p>
<p>Each of these parameters has a corresponding command-line option that can be passed to <i>svnnotify</i>. The options have the same names as these parameters, but any underscores you see here should be replaced with dashes when passed to <i>svnnotify</i>. Most also have a corresponding single-character option. On Perl 5.8 and higher, If you pass parameters to &quot;new()&quot;, they <b>must</b> be decoded into Perl's internal form if they have any non-ASCII characters.</p>
<p>Supported parameters:</p>
<dl> 
<dt>repos_path</dt> 
<dd> <pre>  svnnotify --repos-path &quot;$PATH&quot;
  svnnotify -p &quot;$PATH&quot;
    </pre> <p>The path to the Subversion repository. The path is passed as the first argument when Subversion executes <i>post-commit</i>. So you can simply pass $1 to this parameter if you like. See the documentation in <i>post-commit</i> for details. Required.</p> </dd> 
<dt>revision</dt> 
<dd> <pre>  svnnotify --revision &quot;$REV&quot;
  svnnotify -r &quot;$REV&quot;
    </pre> <p>The revision number for the current commit. The revision number is passed as the second argument when Subversion executes <i>post-commit</i>. So you can simply pass $2 to this parameter if you like. See the documentation in <i>post-commit</i> for details. Required.</p> </dd> 
<dt>to</dt> 
<dd> <pre>  svnnotify --to commiters@example.com
  svnnotify -t commiters@example.com --to managers@example.com
    </pre> <p>The address or addresses to which to send the notification email. Can be used multiple times to specify multiple addresses. This parameter is required unless either &quot;to_regex_map&quot; or &quot;to_email_map&quot; is specified.</p> </dd> 
<dt>to_regex_map</dt> 
<dd> <pre>  svnnotify --to-regex-map translate@example.com=L18N \
            -x legal@example.com=License
    </pre> <p>This parameter specifies a hash reference of email addresses to regular expression strings. SVN::Notify will compile the regular expression strings into regular expression objects, and then send notification messages if and only if the name of one or more of the paths affected by a commit matches the regular expression. This is a good way to have a notification email sent to a particular mail address (or comma-delimited list of addresses) only for certain parts of the subversion tree. This parameter is required unless &quot;to&quot; or &quot;to_email_map&quot; is specified.</p> <p>The command-line options, &quot;--to-regex_map&quot; and &quot;-x&quot;, can be specified any number of times, once for each entry in the hash to be passed to &quot;new()&quot;. The value passed to the option must be in the form of the key and the value separated by an equal sign. Consult the Getopt::Long documentation for more information.</p> <p>Here's an example complements of Matt Doar of how to use &quot;to_regex_map&quot; to do per-branch matching:</p>  <pre>  author=`svnlook author $REPOS -r $REV`
  # The mail regexes should match all the top-level directories
  /usr/bin/svnnotify --repos-path &quot;$REPOS&quot; --revision &quot;$REV&quot; \
  -x eng-bar@example.com,${EXTRAS}=&quot;^Bar&quot; \
  -x eng-foo@example.com,${EXTRAS}=&quot;^trunk/Foo|^branches/Foo|^tags/Foo&quot; \
  -x $author@example.com=&quot;^users&quot; --subject-cx
    </pre> </dd> 
<dt>to_email_map</dt> 
<dd> <pre>  svnnotify --to-email-map L18N=translate@example.com \
            --to-email-map License=legal@example.com
    </pre> <p>The inverse of &quot;to_regex_map&quot;: The regular expression is the hash key and the email address or addresses are the value.</p> </dd> 
<dt>from</dt> 
<dd> <pre>  svnnotify --from somewhere@example.com
  svnnotify -f elsewhere@example.com
    </pre> <p>The email address to use in the &quot;From&quot; line of the email. If not specified, SVN::Notify will use the username from the commit, as returned by &quot;svnlook info&quot;.</p> </dd> 
<dt>user_domain</dt> 
<dd> <pre>  svnnotify --user-domain example.com
  svnnotify -D example.net
    </pre> <p>A domain name to append to the username for the &quot;From&quot; header of the email. During a Subversion commit, the username returned by &quot;svnlook info&quot; is usually something like a Unix login name. SVN::Notify will use this username in the email &quot;From&quot; header unless the &quot;from&quot; parameter is specified. If you wish to have the username take the form of a real email address, specify a domain name and SVN::Notify will append &quot;\@$domain_name&quot; to the username in order to create a real email address. This can be useful if all of your committers have an email address that corresponds to their username at the domain specified by the &quot;user_domain&quot; parameter.</p> </dd> 
<dt>svnlook</dt> 
<dd> <pre>  svnnotify --svnlook /path/to/svnlook
  svnnotify -l /path/to/svnlook
    </pre> <p>The location of the <i>svnlook</i> executable. If not specified, SVN::Notify will search through the directories in the $PATH environment variable, plus in <i>/usr/local/bin</i> and <i>/usr/sbin</i>, for an <i>svnlook</i> executable. Specify a full path to <i>svnlook</i> via this option or by setting the $SVNLOOK environment variable if <i>svnlook</i> isn't in your path or to avoid loading File::Spec.</p> <p>It's important to provide a complete path to <i>svnlook</i> because the environment during the execution of <i>post-commit</i> is anemic, with nary a $PATH environment variable to be found. So if <i>svnnotify</i> appears not to be working at all (and Subversion seems loathe to log when it dies!), make sure that you have specified the complete path to a working <i>svnlook</i> executable.</p> </dd> 
<dt>sendmail</dt> 
<dd> <pre>  svnnotify --sendmail /path/to/sendmail
  svnnotify -s /path/to/sendmail
    </pre> <p>The location of the <i>sendmail</i> executable. If neither the &quot;sendmail&quot; nor the &quot;smtp&quot; parameter is specified, SVN::Notify will search through the directories in the $PATH environment variable, plus in <i>/usr/local/bin</i> and <i>/usr/sbin</i>, for an <i>sendmail</i> executable. Specify a full path to <i>sendmail</i> via this option or by setting the $SENDMAIL environment variable if <i>sendmail</i> isn't in your path or to avoid loading File::Spec. The same caveats as applied to the location of the <i>svnlook</i> executable apply here.</p> </dd> 
<dt>set_sender</dt> 
<dd> <pre>  svnnotify --set-sender
  svnnotify -E
    </pre> <p>Uses the &quot;-f&quot; option to &quot;sendmail&quot; to set the envelope sender address of the email to the same address as is used for the &quot;From&quot; header. If you're also using the &quot;from&quot; option, be sure to make it <b>only</b> an email address. Don't include any other junk in it, like a sender's name. Ignored when using &quot;smtp&quot;.</p> </dd> 
<dt>smtp</dt> 
<dd> <pre>  svnnotify --smtp smtp.example.com
    </pre> <p>The address for an SMTP server through which to send the notification email. If unspecified, SVN::Notify will use <i>sendmail</i> to send the message. If <i>sendmail</i> is not installed locally (such as on Windows boxes!), you <i>must</i> specify an SMTP server.</p> </dd> 
<dt>smtp_tls</dt> 
<dd> <pre>  svnnotify --smtp-tls
    </pre> <p>Use TLS authentication and encrypted channels for connecting with the server. Usually, TLS servers will require user/password authentication.</p> </dd> 
<dt>smtp_user</dt> 
<dd> <pre>  svnnotify --smtp-user myuser
    </pre> <p>The user name for SMTP authentication. If this option is specified, SVN::Notify will use Net::SMTP_auth to send the notification message, and will of course authenticate to the SMTP server.</p> </dd> 
<dt>smtp_pass</dt> 
<dd> <pre>  svnnotify --smtp-pass mypassword
    </pre> <p>The password for SMTP authentication. Use in parallel with &quot;smtp_user&quot;.</p> </dd> 
<dt>smtp_port</dt> 
<dd> <pre>  svnnotify --smtp-port 465
    </pre> <p>The port for an SMTP server through which to send the notification email. The default port is 25.</p> </dd> 
<dt>smtp_authtype</dt> 
<dd> <pre>  svnnotify --smtp-authtype authtype
    </pre> <p>Deprecated in SVN::Notify 2.83, where it has become a no-op. The auth type is determined by the contents returned by the SMTP server's response to the &quot;EHLO&quot; command. See &quot;TLS and AUTHentication&quot; in Net::SMTP::TLS for details.</p> </dd> 
<dt>encoding</dt> 
<dd> <pre>  svnnotify --encoding UTF-8
  svnnotify -c Big5
    </pre> <p>The character set typically used on the repository for log messages, file names, and file contents. Used to specify the character set in the email Content-Type headers and, when the &quot;language&quot; parameter is specified, the $LANG environment variable when launching &quot;sendmail&quot;. See &quot;Character Encoding Support&quot; for more information. Defaults to &quot;UTF-8&quot;.</p> </dd> 
<dt>charset</dt> 
<dd> <pre>  svnnotify --charset UTF-8
    </pre> <p>Deprecated. Use &quot;encoding&quot; instead.</p> </dd> 
<dt>svn_encoding</dt> 
<dd> <pre>  svnnotify --svn-encoding euc-jp
    </pre> <p>The character set used in files and log messages managed in Subversion. It's useful to set this option if you store files in Subversion using one character set but want to send notification messages in a different character set. Therefore &quot;encoding&quot; would be used for the notification message, and &quot;svn_encoding&quot; would be used to read in data from Subversion. See &quot;Character Encoding Support&quot; for more information. Defaults to the value stored in &quot;encoding&quot;.</p> </dd> 
<dt>diff_encoding</dt> 
<dd> <pre>  svnnotify --diff-encoding iso-2022-jp
    </pre> <p>The character set used by files in Subversion, and thus present in the the diff. It's useful to set this option if you store files in Subversion using one character write log messages in a different character set. Therefore &quot;svn_encoding&quot; would be used to read the log message and &quot;diff_encoding&quot; would be used to read the diff from Subversion. See &quot;Character Encoding Support&quot; for more information. Defaults to the value stored in &quot;svn_encoding&quot;.</p> </dd> 
<dt>language</dt> 
<dd> <pre>  svnnotify --language fr
  svnnotify -g i-klingon
    </pre> <p>The language typically used on the repository for log messages, file names, and file contents. Used to specify the email Content-Language header and to set the $LANG environment variable to &quot;$notify-&gt;language . '.' . $notify-&gt;encoding&quot; before executing &quot;svnlook&quot; and &quot;sendmail&quot; (but not for sending data to Net::SMTP). Undefined by default, meaning that no Content-Language header is output and the $LANG environment variable will not be set. See &quot;Character Encoding Support&quot; for more information.</p> </dd> 
<dt>with_diff</dt> 
<dd> <pre>  svnnotify --with-diff
  svnnotify -d
    </pre> <p>A boolean value specifying whether or not to include the output of &quot;svnlook diff&quot; in the notification email. The diff will be inline at the end of the email unless the &quot;attach_diff&quot; parameter specifies a true value.</p> </dd> 
<dt>attach_diff</dt> 
<dd> <pre>  svnnotify --attach-diff
  svnnotify -a
    </pre> <p>A boolean value specifying whether or not to attach the output of &quot;svnlook diff&quot; to the notification email. Rather than being inline in the body of the email, this parameter causes SVN::Notify to attach the diff as a separate file, named for the user who triggered the commit and the date and time UTC at which the commit took place. Specifying this parameter to a true value implicitly sets the &quot;with_diff&quot; parameter to a true value.</p> </dd> 
<dt>diff_switches</dt> 
<dd> <pre>  svnnotify --diff-switches '--no-diff-added'
  svnnotify -w '--no-diff-deleted'
    </pre> <p>Switches to pass to &quot;svnlook diff&quot;, such as &quot;--no-diff-deleted&quot; and &quot;--no-diff-added&quot;. And who knows, maybe someday it will support the same options as &quot;svn diff&quot;, such as &quot;--diff-cmd&quot; and &quot;--extensions&quot;. Only relevant when used with &quot;with_diff&quot; or &quot;attach_diff&quot;.</p> </dd> 
<dt>diff_content_type</dt> 
<dd> <pre>  svnnotify --diff-content-type 'text/x-diff'
    </pre> <p>Sets the Content-Type header for attached diffs. The default, if this parameter is not passed, is 'text/plain'. This parameter has no effect if '--attach-diff' is not specified.</p> </dd> 
<dt>reply_to</dt> 
<dd> <pre>  svnnotify --reply-to devlist@example.com
  svnnotify -R developers@example.net
    </pre> <p>The email address to use in the &quot;Reply-To&quot; header of the notification email. No &quot;Reply-To&quot; header will be added to the email if no value is specified for the &quot;reply_to&quot; parameter.</p> </dd> 
<dt>add_headers</dt> 
<dd> <pre>  svnnotify --add-header X-Approve=letMeIn
    </pre> <p>Add a header to the notification email message. The header name and its value must be separated by an equals sign. Specify the option multiple times in order to add multiple headers. Headers with the same names are allowed. Not to be confused with the &quot;--header&quot; option, which adds introductory text to the beginning of the email body.</p> </dd> 
<dt>subject_prefix</dt> 
<dd> <pre>  svnnotify --subject-prefix [Devlist]
  svnnotify -P [%d (Our-Developers)]
    </pre> <p>An optional string to prepend to the beginning of the subject line of the notification email. If it contains '%d', it will be used to place the revision number; otherwise it will simply be prepended to the subject, which will contain the revision number in brackets.</p> </dd> 
<dt>subject_cx</dt> 
<dd> <pre>  svnnotify --subject-cx
  svnnotify -C
    </pre> <p>A boolean value indicating whether or not to include a the context of the commit in the subject line of the email. In a commit that affects multiple files, the context will be the name of the shortest directory affected by the commit. This should indicate up to how high up the Subversion repository tree the commit had an effect. If the commit affects a single file, then the context will simply be the name of that file.</p> </dd> 
<dt>strip_cx_regex</dt> 
<dd> <pre>  svnnotify --strip-cx-regex '^trunk/'
  svnnotify --strip-cx-regex '^trunk/' --strip-cx-regex '^branches/'
  svnnotify -X '^trunk'
  svnnotify -X '^trunk' -X '^branches'
    </pre> <p>One or more regular expressions to be used to strip out parts of the subject context. This can be useful for very deep Subversion trees, where the commits you're sending will always be sent from a particular subtree, so you'd like to remove part of the tree. Used only if &quot;subject_cx&quot; is set to a true value. Pass an array reference if calling &quot;new()&quot; directly.</p> </dd> 
<dt>no_first_line</dt> 
<dd> <pre>  svnnotify --no-first-line
  svnnotify -O
    </pre> <p>Omits the first line of the log message from the subject. This is most useful when used in combination with the &quot;subject_cx&quot; parameter, so that just the commit context is displayed in the subject and no part of the log message.</p> </dd> 
<dt>header</dt> 
<dd> <pre>  svnnotify --header 'SVN::Notify is brought to you by Kineticode.
    </pre> <p>Adds a specified text to each message as a header at the beginning of the body of the message. Not to be confused with the &quot;--add-header&quot; option, which adds a header to the headers section of the email.</p> </dd> 
<dt>footer</dt> 
<dd> <pre>  svnnotify --footer 'Copyright (R) by Kineticode, Inc.'
    </pre> <p>Adds a specified text to each message as a footer at the end of the body of the message.</p> </dd> 
<dt>max_sub_length</dt> 
<dd> <pre>  svnnotify --max-sub-length 72
  svnnotify -i 76
    </pre> <p>The maximum length of the notification email subject line. SVN::Notify includes the first line of the commit log message, or the first sentence of the message (defined as any text up to the string &quot;. &quot;), whichever is shorter. This could potentially be quite long. To prevent the subject from being over a certain number of characters, specify a maximum length here, and SVN::Notify will truncate the subject to the last word under that length.</p> </dd> 
<dt>max_diff_length</dt> 
<dd> <pre>  svnnotify --max-diff-length 1024
    </pre> <p>The maximum length of the diff (attached or in the body). The diff output is truncated at the last line under the maximum character count specified and then outputs an additional line indicating that the maximum diff size was reached and output truncated. This is helpful when a large diff output could cause a message to bounce due to message size.</p> </dd> 
<dt>handler</dt> 
<dd> <pre>  svnnotify --handler HTML
  svnnotify -H HTML
    </pre> <p>Specify the subclass of SVN::Notify to be constructed and returned, and therefore to handle the notification. Of course you can just use a subclass directly, but this parameter is designed to make it easy to just use &quot;SVN::Notify-&gt;new&quot; without worrying about loading subclasses, such as in <i>svnnotify</i>. Be sure to read the documentation for your subclass of choice, as there may be additional parameters and existing parameters may behave differently.</p> </dd> 
<dt>filters</dt> 
<dd> <pre>  svnnotify --filter Trac -F My::Filter
  SVN::Notify-&gt;new( %params, filters =&gt; ['Markdown', 'My::Filter'] );
    </pre> <p>Specify a more module to be loaded in the expectation that it defines output filters. For example, SVN::Notify::Filter::Trac loads a filter that converts log messages from Trac's markup format to HTML. SVN::Notify::Filter::Markdown, available on CPAN, does the same for Markdown format. Check CPAN for other SVN::Notify filter modules.</p> <p>This command-line option can be specified more than once to load multiple filters. The &quot;filters&quot; parameter to &quot;new()&quot; should be an array reference of modules names. If a value contains &quot;::&quot;, it is assumed to be a complete module name. Otherwise, it is assumed to be in the SVN::Notify::Filter name space. See SVN::Notify::Filter for details on writing your own output filters (it's really easy, I promise!).</p> </dd> 
<dt>author_url</dt> 
<dd> <pre>  svnnotify --author-url 'http://svn.example.com/changelog/~author=%s/repos'
  svnnotify --A 'mailto:%s@example.com'
    </pre> <p>If a URL is specified for this parameter, then it will be used to create a link for the current author. The URL can have the &quot;%s&quot; format where the author's username should be put into the URL.</p> </dd> 
<dt>revision_url</dt> 
<dd> <pre>  svnnotify --revision-url 'http://svn.example.com/changelog/?cs=%s'
  svnnotify -U 'http://svn.example.com/changelog/?cs=%s'
    </pre> <p>If a URL is specified for this parameter, then it will be used to create a link to the Subversion browser URL corresponding to the current revision number. It will also be used to create links to any other revision numbers mentioned in the commit message. The URL must have the &quot;%s&quot; format where the Subversion revision number should be put into the URL.</p> </dd> 
<dt>svnweb_url</dt> 
<dd> <pre>  svnnotify --svnweb-url 'http://svn.example.com/index.cgi/revision/?rev=%s'
  svnnotify -S 'http://svn.example.net/index.cgi/revision/?rev=%s'
    </pre> <p>Deprecated. Use &quot;revision_url&quot; instead.</p> </dd> 
<dt>viewcvs_url</dt> 
<dd> <pre>  svnnotify --viewcvs-url 'http://svn.example.com/viewcvs/?rev=%s&amp;view=rev'
    </pre> <p>Deprecated. Use &quot;revision_url&quot; instead.</p> </dd> 
<dt>ticket_map</dt> 
<dd> <pre>  svnnotify --ticket-map '\[?#\s*(\d+)\s*\]?=http://example.com/ticket?id=%s' \
            --ticket-map 'rt=http://rt.cpan.org/NoAuth/Bugs.html?id=%s' \
            --ticket-map '\b([A-Z0-9]+-\d+)\b=http://jira/browse/%s'
    </pre> <p>Specifies a mapping between a regular expression and a URL. The regular expression should return a single match to be interpolated into the URL, which should be a &quot;sprintf&quot; format using &quot;%s&quot; to place the match (usually the ticket identifier) from the regex. The command-line option may be specified any number of times for different ticketing systems. To the API, it must be passed as a hash reference.</p> <p>The first example matches &quot;[#1234]&quot; or &quot;#1234&quot; or &quot;[# 1234]&quot;. This regex should be as specific as possible, preferably wrapped in &quot;\b&quot; to match word boundaries. If you're using SVN::Notify::HTML, be sure to read its documentation for a different regular expression requirement!</p> <p>Optionally, the key value can be a placeholder for a regular expression used internally by SVN::Notify to match strings typically used for well-known ticketing systems. Those keys are:</p> </dd>
</dl> <dl> 
<dt>rt</dt> 
<dd>Matches Request Tracker (RT) ticket references of the form &quot;Ticket # 12&quot;, &quot;ticket 6&quot;, &quot;RT # 52&quot;, &quot;rt 52&quot;, &quot;RT-Ticket # 213&quot; or even &quot;Ticket#1066&quot;.</dd> 
<dt>bugzilla</dt> 
<dd>Matches Bugzilla bug references of the form &quot;Bug # 12&quot; or &quot;bug 6&quot; or even &quot;Bug#1066&quot;.</dd> 
<dt>jira</dt> 
<dd>Matches JIRA references of the form &quot;JRA-1234&quot;.</dd> 
<dt>gnats</dt> 
<dd>Matches GnatsWeb references of the form &quot;PR 1234&quot;.</dd>
</dl> 
<dl> 
<dt>rt_url</dt> 
<dd> <pre>  svnnotify --rt-url 'http://rt.cpan.org/NoAuth/Bugs.html?id=%s'
  svnnotify -T 'http://rt.perl.org/NoAuth/Bugs.html?id=%s'
    </pre> <p>A shortcut for &quot;--ticket-map 'rt=$url'&quot; provided for backwards compatibility.</p> </dd> 
<dt>bugzilla_url</dt> 
<dd> <pre>  svnnotify --bugzilla-url 'http://bugzilla.mozilla.org/show_bug.cgi?id=%s'
  svnnotify -B 'http://bugs.bricolage.cc/show_bug.cgi?id=%s'
    </pre> <p>A shortcut for &quot;--ticket-map 'bugzilla=$url'&quot; provided for backwards compatibility.</p> </dd> 
<dt>jira_url</dt> 
<dd> <pre>  svnnotify --jira-url 'http://jira.atlassian.com/secure/ViewIssue.jspa?key=%s'
  svnnotify -J 'http://nagoya.apache.org/jira/secure/ViewIssue.jspa?key=%s'
    </pre> <p>A shortcut for &quot;--ticket-map 'jira=$url'&quot; provided for backwards compatibility.</p> </dd> 
<dt>gnats_url</dt> 
<dd> <pre>  svnnotify --gnats-url 'http://gnatsweb.example.com/cgi-bin/gnatsweb.pl?cmd=view&amp;pr=%s'
  svnnotify -G 'http://gnatsweb.example.com/cgi-bin/gnatsweb.pl?cmd=view&amp;pr=%s'
    </pre> <p>A shortcut for &quot;--ticket-map 'gnats=$url'&quot; provided for backwards compatibility.</p> </dd> 
<dt>ticket_url</dt> 
<dd> <pre>  svnnotify --ticket-url 'http://ticket.example.com/showticket.html?id=%s'
    </pre> <p>Deprecated. Use &quot;ticket_map&quot;, instead.</p> </dd> 
<dt>ticket_regex</dt> 
<dd> <pre>  svnnotify --ticket-regex '\[?#\s*(\d+)\s*\]?'
    </pre> <p>Deprecated. Use &quot;ticket_map&quot;, instead.</p> </dd> 
<dt>verbose</dt> 
<dd> <pre>  svnnotify --verbose -V
    </pre> <p>A value between 0 and 3 specifying how verbose SVN::Notify should be. The default is 0, meaning that SVN::Notify will be silent. A value of 1 causes SVN::Notify to output some information about what it's doing, while 2 and 3 each cause greater verbosity. To set the verbosity on the command line, simply pass the &quot;--verbose&quot; or &quot;-V&quot; option once for each level of verbosity, up to three times. Output from SVN::Notify is sent to &quot;STDOUT&quot;.</p> </dd> 
<dt>boundary</dt> 
<dd>The boundary to use between email body text and attachments. This is normally generated by SVN::Notify.</dd> 
<dt>subject</dt> 
<dd>The subject of the email to be sent. This attribute is normally generated by &quot;prepare_subject()&quot;.</dd>
</dl> <h3>Class Methods</h3>
<p><i>content_type</i></p>

<pre>  my $content_type = SVN::Notify-&gt;content_type;
</pre>
<p>Returns the content type of the notification message, &quot;text/plain&quot;. Used to set the Content-Type header for the message.</p>
<p><i>register_attributes</i></p>

<pre>  SVN::Notify::Subclass-&gt;register_attributes(
      foo_attr =&gt; 'foo-attr=s',
      bar      =&gt; 'bar',
      bat      =&gt; undef,
  );
</pre>
<p>This class method is used by subclasses to register new attributes. Pass in a list of key/value pairs, where the keys are the attribute names and the values are option specifications in the format required by Getopt::Long. SVN::Notify will create accessors for each attribute, and if the corresponding value is defined, it will be used by the &quot;get_options()&quot; class method to get a command-line option value.</p>
<p>See &lt;LSVN::Notify::HTML|SVN::Notify::HTML&gt; for an example usage of &quot;register_attributes()&quot;.</p>
<p><i>get_options</i></p>

<pre>  my $options = SVN::Notify-&gt;get_options;
</pre>
<p>Parses the command-line options in @ARGV to a hash reference suitable for passing as the parameters to &quot;new()&quot;. See &quot;new&quot; for a complete list of the supported parameters and their corresponding command-line options.</p>
<p>This method use Getopt::Long to parse @ARGV. It then looks for any &quot;handler&quot; and &quot;filter&quot; options and, if it finds any, loads the appropriate classes and parses any options they requires from @ARGV. Subclasses and filter classes should use &quot;register_attributes()&quot; to register any attributes and options they require.</p>
<p>After that, on Perl 5.8 and later, it decodes all of the string option from the encoding specified by the &quot;encoding&quot; option or UTF-8. This allows options to be passed to SVN::Notify in that encoding and end up being displayed properly in the resulting notification message.</p>
<p><i>file_label_map</i></p>

<pre>  my $map = SVN::Notify-&gt;file_label_map;
</pre>
<p>Returns a hash reference of the labels to be used for the lists of files. A hash reference of file lists is stored in the &quot;files&quot; attribute after &quot;prepare_files()&quot; has been called. The hash keys in that list correspond to Subversion status codes, and these are mapped to their appropriate labels by the hash reference returned by this method:</p>

<pre>  { U =&gt; 'Modified Paths',
    A =&gt; 'Added Paths',
    D =&gt; 'Removed Paths',
    _ =&gt; 'Property Changed'
  }
</pre>
<p><i>find_exe</i></p>

<pre>  my $exe = SVN::Notify-&gt;find_exe($exe_name);
</pre>
<p>This method searches through the system path, as well as the extra directories <i>/usr/local/bin</i> and <i>/usr/sbin</i> (because they're common paths for &quot;svnlook&quot; and &quot;sendmail&quot; for an executable file with the name $exe_name. The first one it finds is returned with its full path. If none is found, &quot;find_exe()&quot; returns undef.</p> <h2>Instance Interface</h2> <h3>Instance Methods</h3>
<p><i>prepare</i></p>

<pre>  $notifier-&gt;prepare;
</pre>
<p>Prepares the SVN::Notify object, collecting all the data it needs in preparation for sending the notification email. Really it's just a shortcut for:</p>

<pre>  $notifier-&gt;prepare_recipients;
  $notifier-&gt;prepare_contents;
  $notifier-&gt;prepare_files;
  $notifier-&gt;prepare_subject;
</pre>
<p>Only it returns after the call to &quot;prepare_recipients()&quot; if there are no recipients (that is, as when recipients are specified solely by the &quot;to_regex_map&quot; or &quot;to_email_map&quot; parameter and none of the regular expressions match any of the affected directories).</p>
<p><i>prepare_recipients</i></p>

<pre>  $notifier-&gt;prepare_recipients;
</pre>
<p>Collects and prepares a list of the notification recipients. The recipients are a combination of the value passed to the &quot;to&quot; parameter as well as any email addresses specified as keys in the hash reference passed &quot;to_regex_map&quot; parameter or values passed to the &quot;to_email_map&quot; parameter, where the corresponding regular expressions stored in the hash matches one or more of the names of the directories affected by the commit.</p>
<p>If the <i>subject_cx</i> parameter to &quot;new()&quot; has a true value, &quot;prepare_recipients()&quot; also determines the directory name to use for the context.</p>
<p><i>prepare_contents</i></p>

<pre>  $notifier-&gt;prepare_contents;
</pre>
<p>Prepares the contents of the commit message, including the name of the user who triggered the commit (and therefore the contents of the &quot;From&quot; header to be used in the email) and the log message.</p>
<p><i>prepare_files</i></p>

<pre>  $notifier-&gt;prepare_files;
</pre>
<p>Prepares the lists of files affected by the commit, sorting them into their categories: modified files, added files, and deleted files. It also compiles a list of files wherein a property was set, which might have some overlap with the list of modified files (if a single commit both modified a file and set a property on it).</p>
<p>If the &quot;subject_cx&quot; parameter was specified and a single file was affected by the commit, then &quot;prepare_files()&quot; will also specify that file name as the context to be used in the subject line of the commit email.</p>
<p><i>prepare_subject</i></p>

<pre>  $notifier-&gt;prepare_subject;
</pre>
<p>Prepares the subject line for the notification email. This method <b>must</b> be called after &quot;prepare_recipients()&quot; and &quot;prepare_files()&quot;, since each of those methods potentially sets up the context for use in the the subject line. The subject may have a prefix defined by the &quot;subject_prefix&quot; parameter to &quot;new()&quot;, it has the revision number, it might have the context if the &quot;subject_cx&quot; specified a true value, and it will have the first sentence or line of the commit, whichever is shorter. The subject may then be truncated to the maximum length specified by the &quot;max_sub_length&quot; parameter.</p>
<p><i>execute</i></p>

<pre>  $notifier-&gt;execute;
</pre>
<p>Sends the notification message. This involves opening a file handle to <i>sendmail</i> or a tied file handle connected to an SMTP server and passing it to &quot;output()&quot;. This is the main method used to send notifications or execute any other actions in response to Subversion activity.</p>
<p><i>output</i></p>

<pre>  $notifier-&gt;output($file_handle);
  $notifier-&gt;output($file_handle, $no_headers);
</pre>
<p>Called internally by &quot;execute()&quot; to output a complete email message. The file a file handle, so that &quot;output()&quot; and its related methods can print directly to the email message. The optional second argument, if true, will suppress the output of the email headers.</p>
<p>Really &quot;output()&quot; is a simple wrapper around a number of other method calls. It is thus essentially a shortcut for:</p>

<pre>    $notifier-&gt;output_headers($out) unless $no_headers;
    $notifier-&gt;output_content_type($out);
    $notifier-&gt;start_body($out);
    $notifier-&gt;output_metadata($out);
    $notifier-&gt;output_log_message($out);
    $notifier-&gt;output_file_lists($out);
    if ($notifier-&gt;with_diff) {
        my $diff_handle = $self-&gt;diff_handle;
        if ($notifier-&gt;attach_diff) {
            $notifier-&gt;end_body($out);
            $notifier-&gt;output_attached_diff($out, $diff_handle);
        } else {
            $notifier-&gt;output_diff($out, $diff_handle);
            $notifier-&gt;end_body($out);
        }
    } else {
        $notifier-&gt;end_body($out);
    }
    $notifier-&gt;end_message($out);
</pre>
<p><i>output_headers</i></p>

<pre>  $notifier-&gt;output_headers($file_handle);
</pre>
<p>Outputs the headers for the notification message headers. Should be called only once for a single email message.</p>
<p><i>output_content_type</i></p>

<pre>  $notifier-&gt;output_content_type($file_handle);
</pre>
<p>Outputs the content type and transfer encoding headers. These demarcate the body of the message. If the &quot;attach_diff&quot; parameter was set to true, then a boundary string will be generated and the Content-Type set to &quot;multipart/mixed&quot; and stored as the &quot;boundary&quot; attribute.</p>
<p>After that, this method outputs the content type returned by &quot;content_type()&quot;, the character set specified by the &quot;encoding&quot; attribute, and a Content-Transfer-Encoding of &quot;8bit&quot;. Subclasses can either rely on this functionality or override this method to provide their own content type headers.</p>
<p><i>start_body</i></p>

<pre>  $notifier-&gt;start_body($file_handle);
</pre>
<p>This method starts the body of the notification message, which means that it outputs the contents of the &quot;header&quot; attribute, if there are any. Otherwise it outputs nothing, but see subclasses for other behaviors.</p>
<p><i>output_metadata</i></p>

<pre>  $notifier-&gt;output_metadata($file_handle);
</pre>
<p>This method outputs the metadata of the commit, including the revision number, author (user), and date of the revision. If the &quot;author_url&quot; or &quot;revision_url&quot; attributes have been set, then the appropriate URL(s) for the revision will also be output.</p>
<p><i>output_log_message</i></p>

<pre>  $notifier-&gt;output_log_message($file_handle);
</pre>
<p>Outputs the commit log message, as well as the label &quot;Log Message&quot;.</p>
<p><i>output_file_lists</i></p>

<pre>  $notifier-&gt;output_file_lists($file_handle);
</pre>
<p>Outputs the lists of modified, added, and deleted files, as well as the list of files for which properties were changed. The labels used for each group are pulled in from the &quot;file_label_map()&quot; class method.</p>
<p><i>end_body</i></p>

<pre>  $notifier-&gt;end_body($file_handle);
</pre>
<p>Closes out the body of the email by outputting the contents of the &quot;footer&quot; attribute, if any, and then a couple of newlines. Designed to be called when the body of the message is complete, and before any call to &quot;output_attached_diff()&quot;.</p>
<p><i>output_diff</i></p>

<pre>  $notifier-&gt;output_diff($out_file_handle, $diff_file_handle);
</pre>
<p>Reads diff data from $diff_file_handle and outputs it to to $out_file_handle.</p>
<p><i>output_attached_diff</i></p>

<pre>  $notifier-&gt;output_attached_diff($out_file_handle, $diff_file_handle);
</pre>
<p>Reads diff data from $diff_file_handle and outputs it to to $out_file_handle as an attachment.</p>
<p><i>end_message</i></p>

<pre>  $notifier-&gt;end_message($file_handle);
</pre>
<p>Outputs the final part of the message,. In this case, that means only a boundary if the &quot;attach_diff&quot; parameter is true. Designed to be called after any call to &quot;output_attached_diff()&quot;.</p>
<p><i>run_ticket_map</i></p>

<pre>  $notifier-&gt;run_ticket_map( \&amp;callback, @params );
</pre>
<p>Loops over the ticket systems you have defined, calling the $callback function for each one, passing to it the regex, url and @params specified as its parameters.</p>
<p><i>run_filters</i></p>

<pre>  $data = $notifier-&gt;run_filters( $output_type =&gt; $data );
</pre>
<p>Runs the filters for $output_type on $data. Used internally by SVN::Notify and by subclasses.</p>
<p><i>filters_for</i></p>

<pre>  my $filters = $notifier-&gt;filters_for( $output_type );
</pre>
<p>Returns an array reference of of the filters loaded for $output_type. Returns &quot;undef&quot; if there are no filters have been loaded for $output_type.</p>
<p><i>diff_handle</i></p>

<pre>  my $diff = $notifier-&gt;diff_handle;
  while (&lt;$diff&gt;) { print }
</pre>
<p>Returns a file handle reference providing access to the the commit diff. It will usually be passed as the second argument to &quot;output_diff()&quot; or &quot;output_attached_diff()&quot;.</p> <h3>Accessors</h3>
<p><i>repos_path</i></p>

<pre>  my $repos_path = $notifier-&gt;repos_path;
  $notifier = $notifier-&gt;repos_path($repos_path);
</pre>
<p>Gets or sets the value of the &quot;repos_path&quot; attribute.</p>
<p><i>revision</i></p>

<pre>  my $revision = $notifier-&gt;revision;
  $notifier = $notifier-&gt;revision($revision);
</pre>
<p>Gets or sets the value of the &quot;revision&quot; attribute.</p>
<p><i>to</i></p>

<pre>  my $to = $notifier-&gt;to;
  $notifier = $notifier-&gt;to($to);
  my @tos = $notifier-&gt;to;
  $notifier = $notifier-&gt;to(@tos);
</pre>
<p>Gets or sets the list of values stored in the &quot;to&quot; attribute. In a scalar context, it returns only the first value in the list, for backwards compatibility with older versions of SVN::Notify. In list context, it of course returns the entire list. Pass in one or more values to set all of the values for the &quot;to&quot; attribute.</p>
<p><i>to_regex_map</i></p>

<pre>  my $to_regex_map = $notifier-&gt;to_regex_map;
  $notifier = $notifier-&gt;to_regex_map($to_regex_map);
</pre>
<p>Gets or sets the value of the &quot;to_regex_map&quot; attribute, which is a hash reference of email addresses mapped to regular expressions.</p>
<p><i>to_email_map</i></p>

<pre>  my $to_email_map = $notifier-&gt;to_email_map;
  $notifier = $notifier-&gt;to_email_map($to_email_map);
</pre>
<p>Gets or sets the value of the &quot;to_email_map&quot; attribute, which is a hash reference of regular expressions mapped to email addresses.</p>
<p><i>from</i></p>

<pre>  my $from = $notifier-&gt;from;
  $notifier = $notifier-&gt;from($from);
</pre>
<p>Gets or sets the value of the &quot;from&quot; attribute.</p>
<p><i>user_domain</i></p>

<pre>  my $user_domain = $notifier-&gt;user_domain;
  $notifier = $notifier-&gt;user_domain($user_domain);
</pre>
<p>Gets or sets the value of the &quot;user_domain&quot; attribute.</p>
<p><i>svnlook</i></p>

<pre>  my $svnlook = $notifier-&gt;svnlook;
  $notifier = $notifier-&gt;svnlook($svnlook);
</pre>
<p>Gets or sets the value of the &quot;svnlook&quot; attribute.</p>
<p><i>sendmail</i></p>

<pre>  my $sendmail = $notifier-&gt;sendmail;
  $notifier = $notifier-&gt;sendmail($sendmail);
</pre>
<p>Gets or sets the value of the &quot;sendmail&quot; attribute.</p>
<p><i>set_sender</i></p>

<pre>  my $set_sender = $notifier-&gt;set_sender;
  $notifier = $notifier-&gt;set_sender($set_sender);
</pre>
<p>Gets or sets the value of the &quot;set_sender&quot; attribute.</p>
<p><i>smtp</i></p>

<pre>  my $smtp = $notifier-&gt;smtp;
  $notifier = $notifier-&gt;smtp($smtp);
</pre>
<p>Gets or sets the value of the &quot;smtp&quot; attribute.</p>
<p><i>encoding</i></p>

<pre>  my $encoding = $notifier-&gt;encoding;
  $notifier = $notifier-&gt;encoding($encoding);
</pre>
<p>Gets or sets the value of the &quot;encoding&quot; attribute. &quot;charset&quot; is an alias preserved for backward compatibility.</p>
<p><i>svn_encoding</i></p>

<pre>  my $svn_encoding = $notifier-&gt;svn_encoding;
  $notifier = $notifier-&gt;svn_encoding($svn_encoding);
</pre>
<p>Gets or sets the value of the &quot;svn_encoding&quot; attribute.</p>
<p><i>diff_encoding</i></p>

<pre>  my $diff_encoding = $notifier-&gt;diff_encoding;
  $notifier = $notifier-&gt;diff_encoding($diff_encoding);
</pre>
<p>Gets or sets the value of the &quot;diff_encoding&quot; attribute.</p>
<p><i>language</i></p>

<pre>  my $language = $notifier-&gt;language;
  $notifier = $notifier-&gt;language($language);
</pre>
<p>Gets or sets the value of the &quot;language&quot; attribute.</p>
<p><i>env_lang</i></p>

<pre>  my $env_lang = $notifier-&gt;env_lang;
  $notifier = $notifier-&gt;env_lang($env_lang);
</pre>
<p>Gets or sets the value of the &quot;env_lang&quot; attribute, which is set to &quot;$notify-&gt;language . '.' . $notify-&gt;encoding&quot; when &quot;language&quot; is set, and otherwise is &quot;undef&quot;. This attribute is used to set the $LANG environment variable, if it is not already set by the environment, before executing &quot;sendmail&quot;.</p>
<p><i>svn_env_lang</i></p>

<pre>  my $svn_env_lang = $notifier-&gt;svn_env_lang;
  $notifier = $notifier-&gt;svn_env_lang($svn_env_lang);
</pre>
<p>Gets or sets the value of the &quot;svn_env_lang&quot; attribute, which is set to &quot;$notify-&gt;language . '.' . $notify-&gt;svn_encoding&quot; when &quot;language&quot; is set, and otherwise is &quot;undef&quot;. This attribute is used to set the $LANG environment variable, if it is not already set by the environment, before executing &quot;svnlook&quot;. It is not used for &quot;svnlook diff&quot;, however, as the diff itself will be emitted in raw octets except for headers such as &quot;Modified&quot;, which need to be in English so that subclasses can parse them. Thus, $LANG is always set to &quot;C&quot; for the execution of &quot;svnlook diff&quot;.</p>
<p><i>with_diff</i></p>

<pre>  my $with_diff = $notifier-&gt;with_diff;
  $notifier = $notifier-&gt;with_diff($with_diff);
</pre>
<p>Gets or sets the value of the &quot;with_diff&quot; attribute.</p>
<p><i>attach_diff</i></p>

<pre>  my $attach_diff = $notifier-&gt;attach_diff;
  $notifier = $notifier-&gt;attach_diff($attach_diff);
</pre>
<p>Gets or sets the value of the &quot;attach_diff&quot; attribute.</p>
<p><i>diff_switches</i></p>

<pre>  my $diff_switches = $notifier-&gt;diff_switches;
  $notifier = $notifier-&gt;diff_switches($diff_switches);
</pre>
<p>Gets or sets the value of the &quot;diff_switches&quot; attribute.</p>
<p><i>reply_to</i></p>

<pre>  my $reply_to = $notifier-&gt;reply_to;
  $notifier = $notifier-&gt;reply_to($reply_to);
</pre>
<p>Gets or sets the value of the &quot;reply_to&quot; attribute.</p>
<p><i>add_headers</i></p>

<pre>  my $add_headers = $notifier-&gt;add_headers;
  $notifier = $notifier-&gt;add_headers({
      'X-Accept' =&gt; [qw(This That)],
      'X-Reject' =&gt; 'Me!',
  });
</pre>
<p>Gets or sets the value of the &quot;add_headers&quot; attribute, which is a hash reference of the headers to be added to the email message. If one header needs to appear multiple times, simply pass the corresponding hash value as an array reference of each value for the header. Not to be confused with the &quot;header&quot; accessor, which gets and sets text to be included at the beginning of the body of the email message.</p>
<p><i>subject_prefix</i></p>

<pre>  my $subject_prefix = $notifier-&gt;subject_prefix;
  $notifier = $notifier-&gt;subject_prefix($subject_prefix);
</pre>
<p>Gets or sets the value of the &quot;subject_prefix&quot; attribute.</p>
<p><i>subject_cx</i></p>

<pre>  my $subject_cx = $notifier-&gt;subject_cx;
  $notifier = $notifier-&gt;subject_cx($subject_cx);
</pre>
<p>Gets or sets the value of the &quot;subject_cx&quot; attribute.</p>
<p><i>strip_cx_regex</i></p>

<pre>  my $strip_cx_regex = $notifier-&gt;strip_cx_regex;
  $notifier = $notifier-&gt;strip_cx_regex($strip_cx_regex);
  my @strip_cx_regexs = $notifier-&gt;strip_cx_regex;
  $notifier = $notifier-&gt;strip_cx_regex(@strip_cx_regexs);
</pre>
<p>Gets or sets the list of values stored in the &quot;strip_cx_regex&quot; attribute. In a scalar context, it returns only the first value in the list; in list context, it of course returns the entire list. Pass in one or more values to set all of the values for the &quot;strip_cx_regex&quot; attribute.</p>
<p><i>max_sub_length</i></p>

<pre>  my $max_sub_length = $notifier-&gt;max_sub_length;
  $notifier = $notifier-&gt;max_sub_length($max_sub_length);
</pre>
<p>Gets or sets the value of the &quot;max_sub_length&quot; attribute.</p>
<p><i>max_diff_length</i></p>

<pre>  my $max_diff_length = $notifier-&gt;max_diff_length;
  $notifier = $notifier-&gt;max_diff_length($max_diff_length);
</pre>
<p>Gets or set the value of the &quot;max_diff_length&quot; attribute.</p>
<p><i>author_url</i></p>

<pre>  my $author_url = $notifier-&gt;author_url;
  $notifier = $notifier-&gt;author_url($author_url);
</pre>
<p>Gets or sets the value of the &quot;author_url&quot; attribute.</p>
<p><i>revision_url</i></p>

<pre>  my $revision_url = $notifier-&gt;revision_url;
  $notifier = $notifier-&gt;revision_url($revision_url);
</pre>
<p>Gets or sets the value of the &quot;revision_url&quot; attribute.</p>
<p><i>svnweb_url</i></p>
<p>Deprecated. Pleas use &quot;revision_url()&quot;, instead.</p>
<p><i>viewcvs_url</i></p>
<p>Deprecated. Pleas use &quot;revision_url()&quot;, instead.</p>
<p><i>verbose</i></p>

<pre>  my $verbose = $notifier-&gt;verbose;
  $notifier = $notifier-&gt;verbose($verbose);
</pre>
<p>Gets or sets the value of the &quot;verbose&quot; attribute.</p>
<p><i>boundary</i></p>

<pre>  my $boundary = $notifier-&gt;boundary;
  $notifier = $notifier-&gt;boundary($boundary);
</pre>
<p>Gets or sets the value of the &quot;boundary&quot; attribute. This string is normally set by a call to &quot;output_headers()&quot;, but may be set ahead of time.</p>
<p><i>user</i></p>

<pre>  my $user = $notifier-&gt;user;
  $notifier = $notifier-&gt;user($user);
</pre>
<p>Gets or sets the value of the &quot;user&quot; attribute, which is set to the value pulled in from <i>svnlook</i> by the call to &quot;prepare_contents()&quot;.</p>
<p><i>date</i></p>

<pre>  my $date = $notifier-&gt;date;
  $notifier = $notifier-&gt;date($date);
</pre>
<p>Gets or sets the value of the &quot;date&quot; attribute, which is set to the value pulled in from <i>svnlook</i> by the call to &quot;prepare_contents()&quot;.</p>
<p><i>message</i></p>

<pre>  my $message = $notifier-&gt;message;
  $notifier = $notifier-&gt;message($message);
</pre>
<p>Gets or sets the value of the &quot;message&quot; attribute, which is set to an array reference of strings by the call to &quot;prepare_contents()&quot;.</p>
<p><i>message_size</i></p>

<pre>  my $message_size = $notifier-&gt;message_size;
  $notifier = $notifier-&gt;message_size($message_size);
</pre>
<p>Gets or sets the value of the &quot;message_size&quot; attribute, which is set to the value pulled in from <i>svnlook</i> by the call to &quot;prepare_contents()&quot;.</p>
<p><i>subject</i></p>

<pre>  my $subject = $notifier-&gt;subject;
  $notifier = $notifier-&gt;subject($subject);
</pre>
<p>Gets or sets the value of the &quot;subject&quot; attribute, which is normally set by a call to &quot;prepare_subject()&quot;, but may be set explicitly.</p>
<p><i>files</i></p>

<pre>  my $files = $notifier-&gt;files;
  $notifier = $notifier-&gt;files($files);
</pre>
<p>Gets or sets the value of the &quot;files&quot; attribute, which is set to a hash reference of change type mapped to arrays of strings by the call to &quot;prepare_files()&quot;.</p>
<p><i>header</i></p>

<pre>  my $header = $notifier-&gt;header;
  $notifier = $notifier-&gt;header($header);
</pre>
<p>Gets or set the value of the &quot;header&quot; attribute. Not to be confused with the &quot;add_headers&quot; attribute, which manages headers to be inserted into the notification email message headers.</p>
<p><i>footer</i></p>

<pre>  my $footer = $notifier-&gt;footer;
  $notifier = $notifier-&gt;footer($footer);
</pre>
<p>Gets or set the value of the &quot;footer&quot; attribute.</p> <h3>Character Encoding Support</h3>
<p>SVN::Notify has comprehensive support for character encodings, but since it cannot always know what encodings your system supports or in which your data is stored in Subversion, it needs your help. In plain English, here's what you need to know to make non-ASCII characters look right in SVN::Notify's messages:</p>
<ul> <li>The encoding for messages <p>To tell SVN::Notify what character encoding to use when it sends messages, use the &quot;--encoding&quot; option. It defaults to &quot;UTF-8&quot;, which should cover the vast majority of needs. You're using it in your code already, right?</p> </li> <li>The character set you use in your log messages <p>To tell SVN::Notify the character encoding that you use in Subversion commit log messages, as well as the names of the files in Subversion, use the &quot;--svn-encoding&quot; option, which defaults to the same value as &quot;--encoding&quot;. If, for example, you write log messages in Big5, pass &quot;--svn-encoding Big5&quot;.</p> </li> <li>The character set you use in your code <p>To tell SVN::Notify the character encoding that you use in the files stored in Subversion, and therefore that will be output in diffs, use the &quot;--diff-encoding&quot; option, which defaults to the same value as &quot;--svn-encoding&quot;. If, for example, you write code in euc-jp but write your commit log messages in some other encoding, pass &quot;--diff-encoding euc-jp&quot;.</p> </li> <li>The locales supported by your OS <p>SVN::Notify uses the values passed to &quot;--encoding&quot;, &quot;--svn-encoding&quot;, and &quot;--diff-encoding&quot; to read in data from <i>svnlook</i>, convert it to Perl's internal encoding, and to output messages in the proper encoding. Most of the time, if you write code in UTF-8 and want messages delivered in UTF-8, you can ignore these options.</p> <p>Sometimes, however, <i>svnlook</i> converts its output to some other encoding. That encoding is controlled by the $LANG environment variable, which corresponds to a locale supported by your OS. (See perllocale for instructions for finding the locales supported by your system.) If your system supports UTF-8 locales but defaults to using some other locale (causing <i>svnlook</i> to output log messages in the wrong encoding), then all you have to do is pass the &quot;--language&quot; option to get SVN::Notify to tell <i>svnlook</i> to use it. For example, if all of your data is in UTF-8, pass &quot;--language en_US&quot; to get SVN::Notify to use the <i>en_US.UTF-8</i> locale. Likewise, pass &quot;--language sv_SE&quot; to force the use of the <i>sv_SE.UTF-8</i> locale.</p> <p>Sometimes, however, the system does not support UTF-8 locales. Or perhaps you use something other than UTF-8 in your log messages or source code. This should be no problem, as SVN::Notify uses the encoding options to determine the locales to use. For example, if your OS offers the <i>en_US.ISO88591</i> locale, pass both &quot;--svn-encoding&quot; and &quot;--language&quot;, like so:</p>  <pre>  --svn-encoding ISO-8859-1 --language en_US
    </pre> <p>SVN::Notify will set the $LANG environment variable to &quot;en_US.ISO88591&quot;, which <i>svnlook</i> will use to convert log messages from its internal form to ISO-8859-1. SVN::Notify will convert the output from <i>svnlook</i> to UTF-8 (or whatever &quot;--encoding&quot; you've specified) before sending the message. Of course, if you have characters that don't correspond to ISO-8859-1, you'll still get some garbage characters. It is ideal when the OS locale supports the same encodings as you use in your source code and log messages, though that's not always the case.</p> <p>And finally, because the names and spellings that OS vendors use for locales can vary widely, SVN::Notify will occasionally get the name of the encoding wrong, in which case you'll see warnings such as this:</p>  <pre>  svnlook: warning: cannot set LC_CTYPE locale
  svnlook: warning: environment variable LANG is en_US.ISO88591
  svnlook: warning: please check that your locale name is correct
    </pre> <p>In such a case, if all of your data and your log messages are stored in the same encoding, you can set the $LANG environment variable directly in your <i>post-commit</i> script before running <i>svnnotify</i>:</p>  <pre>  LANG=en_US.ISO-88591 svnnotify -p &quot;$1&quot; -r &quot;$2&quot;
    </pre> <p>If the $LANG environment variable is already set in this way, SVN::Notify will not set it before shelling out to <i>svnlook</i>.</p> </li>
</ul>
<p>This looks like a lot of information, and it is. But in most cases, if you exclusively use UTF-8 (or ASCII!) in your source code and log messages, and your OS defaults to a UTF-8 locale, things should just work.</p> <h2>See Also</h2>
<dl> 
<dt>SVN::Notify::HTML</dt> 
<dd>HTML notification.</dd> 
<dt>SVN::Notify::HTML::ColorDiff</dt> 
<dd>HTML notification with colorized diff.</dd> 
<dt>SVN::Notify::Filter</dt> 
<dd>How to write output filters for SVN::Notify.</dd> 
<dt>SourceForge Hook Scripts &lt;http://sourceforge.net/apps/trac/sourceforge/wiki/Subversion%20hook%20scripts&gt;</dt> 
<dd>SourceForge.net support for SVN::Notify.</dd> 
<dt>Windows Subversion + Apache + TortoiseSVN + SVN::Notify HOWTO &lt;http://svn.haxx.se/users/archive-2006-05/0593.shtml&gt;</dt> 
<dd>Essential for Windows Subversion users.</dd>
</dl> <h2>Support</h2>
<p>This module is stored in an open GitHub repository &lt;http://github.com/theory/svn-notify/&gt;. Yes, I'm aware of the irony. Nevertheless, feel free to fork and contribute!</p>
<p>Please file bug reports via GitHub Issues &lt;http://github.com/theory/svn-notify/issues/&gt; or by sending mail to bug-SVN-Notify@rt.cpan.org &lt;mailto:bug-SVN-Notify@rt.cpan.org&gt;.</p> <h2>Author</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>Copyright and License</h2>
<p>Copyright (c) 2004-2016 David E. Wheeler. Some Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
