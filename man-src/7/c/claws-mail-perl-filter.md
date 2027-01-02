---
title: "claws-mail-perl-filter(7)"
name: "claws-mail-perl-filter"
section: "7"
letter: "c"
url: "/docs/linux/man/7-claws-mail-perl-filter/"
description: "cm_perl – A Perl Plugin for Claws Mail"
---

<p>cm_perl -- A Perl Plugin for Claws Mail</p> <h2>DESCRIPTION</h2>
<p>This plugin provides an extended filtering engine for the email client Claws Mail. It allows for the use of full Perl power in email filters.</p> <h2>QUICK START</h2>
<p>To get started, you can use the <b>matcherrc2perlfilter.pl</b> script in the <b>tools</b>-directory to translate your old filtering rules to Perl. Simply execute the script and follow the instructions. (note that with recent versions of Claws Mail, this script might not work due to upstream syntax changes. This will get updated in the future. Send me an email if you have problems getting started).</p>
<p>However, you might want to consider reading the rest of this manual and rewriting your rules if you choose to use the plugin, since the Perl code produced by this script is not exactly pretty.</p>
<p>Don't speak Perl? No problem, &quot;perldoc perlintro&quot; should give you enough information to do fancy stuff.</p> <h2>USAGE</h2>
<p>The Perl plugin expects a Perl script file called <b>perl_filter</b> in Claws Mail' config directory (usually $HOME/.claws-mail -- try `claws-mail --config-dir' if you're unsure). If that file doesn't exist on plugin start, an empty one is created. This file, which doesn't need to start with a sha-bang (!#/bin/perl), holds the Perl instructions for your email filters. To encourage some good manners, the code is executed in a &quot;use strict;&quot; environment.</p>
<p>Both Claws Mail' filtering <b>conditions</b> and <b>actions</b> are mapped to Perl functions with corresponding names, wherever this is possible.</p> <h2>FUNCTION LISTING</h2>
<p>For a detailed function description, see section &quot;FUNCTION DESCRIPTIONS&quot;, below.</p>
<dl> 
<dt>Standard Filtering Conditions</dt> 
<dd> <pre> all, marked, unread, deleted, new, replied,
 forwarded, locked, ignore_thread, colorlabel,
 match, matchcase, regexp, S&lt;regexpcase, test,
 size_greater, size_smaller, size_equal,
 score_greater, score_lower, score_equal, age_greater,
 age_lower, partial, tagged
    </pre> </dd> 
<dt>Standard Filtering Actions</dt> 
<dd> <pre> mark, unmark, dele, mark_as_unread, mark_as_read,
 lock, unlock, move, copy, color, execute,
 hide, set_score, change_score, stop, forward,
 forward_as_attachment, redirect, set_tag, unset_tag,
 clear_tags
    </pre> </dd> 
<dt>Fun stuff</dt> 
<dd> <pre> header, body, filepath, extract_addresses,
 move_to_trash, abort, addr_in_addressbook,
 from_in_addressbook, get_attribute_value, SA_is_spam,
 exit, manual, make_sure_folder_exists,
 filter_log, filter_log_verbosity,
 make_sure_tag_exists
    </pre> </dd>
</dl> <h2>FUNCTION DESCRIPTIONS</h2>
<p>In general, after the filtering invoked by the Perl script, the mail is passed on to Claws' internal filtering engine, <i>unless</i> a <b>final</b> rule was hit. Final rules stop not only the Perl filtering script at the point of their occurrence, but also prevent processing that email by Claws' internal filtering engine (this might sound confusing, but you are already familiar with that concept from standard filters: After an email was e.g. <i>move</i>d, the following rules don't apply anymore).</p>
<p>Also, be careful with the way you quote. In particular, remember that the @-sign has a special meaning in Perl, and gets interpolated inside double quotes. See &quot;Quote and Quote-like Operators&quot; in perlop to learn more about quoting and interpolation.</p> <h3>Standard Filtering Conditions</h3>
<dl> 
<dt>all</dt> 
<dd>Returns a true value. Available for completeness only.</dd> 
<dt>marked</dt> 
<dd>Returns a true value if the marked flag is set, false otherwise.</dd> 
<dt>unread</dt> 
<dd>Returns a true value if the unread flag is set, false otherwise.</dd> 
<dt>deleted</dt> 
<dd>Returns a true value if the deleted flag is set, false otherwise.</dd> 
<dt>new</dt> 
<dd>Returns a true value if the new flag is set, false otherwise.</dd> 
<dt>replied</dt> 
<dd>Returns a true value if the replied flag is set, false otherwise.</dd> 
<dt>forwarded</dt> 
<dd>Returns a true value if the forwarded flag is set, false otherwise.</dd> 
<dt>locked</dt> 
<dd>Returns a true value if the locked flag is set, false otherwise.</dd> 
<dt>ignore_thread</dt> 
<dd>Returns a true value if the &quot;Ignore Thread&quot; flag is set, false otherwise.</dd> 
<dt>colorlabel COLOR</dt> 
 
<dt>colorlabel</dt> 
<dd>Returns a true value if message has the color COLOR. COLOR can be either a numeric value between 0 and 7 (with colors corresponding to the internal filtering engine), or the english color name as it is introduced in the filtering dialog (that is, one of: none, orange, red, pink, sky blue, blue, green or brown, while upper and lower case letters make no difference). If COLOR is omitted, 0 (none) is assumed.</dd> 
<dt>size_greater SIZE</dt> 
<dd>Returns a true value if message size is greater than SIZE, false otherwise.</dd> 
<dt>size_smaller SIZE</dt> 
<dd>Returns a true value if message size is smaller than SIZE, false otherwise.</dd> 
<dt>size_equal SIZE</dt> 
<dd>Returns a true value if message size is equal to SIZE, false otherwise.</dd> 
<dt>score_greater SCORE</dt> 
<dd>Returns a true value if message score is greater than SCORE, false otherwise.</dd> 
<dt>score_lower SCORE</dt> 
<dd>Returns a true value if message score is lower than SCORE, false otherwise.</dd> 
<dt>score_equal SCORE</dt> 
<dd>Returns a true value if message score is equal to SCORE, false otherwise.</dd> 
<dt>age_greater AGE</dt> 
<dd>Returns a true value if message age is greater than AGE, false otherwise.</dd> 
<dt>age_lower AGE</dt> 
<dd>Returns a true value if message age is lower than AGE, false otherwise.</dd> 
<dt>partial</dt> 
<dd>Returns a true value if message has only partially been downloaded, false otherwise.</dd> 
<dt>tagged</dt> 
<dd>Returns a true value if the messages has one or more tags.</dd> 
<dt>test</dt> 
<dd>Corresponds the 'test' internal filtering rule. In particular, it accepts the same symbols, namely:</dd>
</dl> <dl> 
<dt>%%</dt> 
<dd>%</dd> 
<dt>%s</dt> 
<dd>Subject</dd> 
<dt>%f</dt> 
<dd>From</dd> 
<dt>%t</dt> 
<dd>To</dd> 
<dt>%c</dt> 
<dd>Cc</dd> 
<dt>%d</dt> 
<dd>Date</dd> 
<dt>%i</dt> 
<dd>Message-ID</dd> 
<dt>%n</dt> 
<dd>Newsgroups</dd> 
<dt>%r</dt> 
<dd>References</dd> 
<dt>%F</dt> 
<dd>Filename -- should not be modified</dd>
</dl> 
<dl> 
<dt>match WHERE WHAT</dt> 
 
<dt>matchcase WHERE WHAT</dt> 
 
<dt>regexp WHERE WHAT</dt> 
 
<dt>regexpcase WHERE WHAT</dt> 
<dd>The matching functions have a special syntax. The first argument is either any of to_or_cc, body_part, headers_part, headers_cont, message, to, from, subject, cc, newsgroups, inreplyto, references, or tag (those strings may or may not be quoted), the pattern matching works on that area. If it is any other string (which must then be quoted), this string is taken to be the name of a header field. <p>The second argument is the string to look for. For match, matchcase, regexp and regexpcase we have case sensitive normal matching, case insensitive normal matching, case sensitive regular expression matching and case insensitive regular expression pattern matching, respectively.</p> <p>The functions return true if the pattern was found, false otherwise.</p> <p>Just as with the built-in filtering engine, the message body is searched and provided as is - no character-set analysis is done. Likewise, no HTML-tags are stripped. It should be possible to use external modules or programs for these tasks though. If you're doing that, drop me a message with your experiences.</p> <p>With Perl having its strengths in pattern matching, using Perl's builtin operators are usually a better option than using these functions.</p> </dd>
</dl> <h3>Standard Filtering Actions</h3>
<p>The actions return a true value upon success, and 'undef' when an error occurred. <i>Final</i> message rules are indicated. (See above for a sketch what a final rule is)</p>
<dl> 
<dt>mark</dt> 
<dd>Mark the message.</dd> 
<dt>unmark</dt> 
<dd>Unmark the message.</dd> 
<dt>dele</dt> 
<dd>Delete the message. Note the name change of Claws Mail' &quot;delete&quot; to &quot;dele&quot;. This is because &quot;delete&quot; is one of Perl's builtin commands which cannot be redefined (if it can, tell me how). <p>This is a <i>final</i> rule.</p> </dd> 
<dt>mark_as_read</dt> 
<dd>Mark the message as read</dd> 
<dt>mark_as_unread</dt> 
<dd>Mark the message as unread</dd> 
<dt>lock</dt> 
<dd>Lock the message</dd> 
<dt>unlock</dt> 
<dd>Remove the message lock</dd> 
<dt>move DESTINATION</dt> 
<dd>Move the message to folder DESTINATION. The folder notation is the same that Claws Mail uses. You can copy &amp; paste from the move dialog of the normal filtering, until you get a feeling for the notation. <p>This is a <i>final</i> rule.</p> </dd> 
<dt>copy DESTINATION</dt> 
<dd>Copy the message to folder DESTINATION. The folder notation is the same that Claws Mail uses. You can copy &amp; paste from the move dialog of the normal filtering, until you get a feeling for the notation.</dd> 
<dt>execute COMMAND</dt> 
<dd>This is the same as the test - rule from section &quot;Standard Filtering Conditions&quot; execpt that it always returns a true value.</dd> 
<dt>hide</dt> 
<dd>Hide the message</dd> 
<dt>set_score SCORE</dt> 
<dd>Set message score to SCORE</dd> 
<dt>change_score SCORE</dt> 
<dd>Change message score by SCORE</dd> 
<dt>stop</dt> 
<dd>Stop Perl script at this point. Note that this is <b>not</b> a final rule, meaning that the email gets passed on to the internal filtering engine. See &quot;abort&quot; below if you don't want that.</dd> 
<dt>forward ACCOUNT, EMAIL</dt> 
<dd>Forward the message to email address EMAIL, using the account ID ACCOUNT as sender account. So far, you have to create a rule in the normal filtering engine to find out that number.</dd> 
<dt>forward_as_attachment, ACCOUNT EMAIL</dt> 
<dd>Forward the message to email address EMAIL in an attachment, using the account ID ACCOUNT as sender account. So far, you have to create a rule in the normal filtering engine to find out that number.</dd> 
<dt>redirect ACCOUNT, EMAIL</dt> 
<dd>Redirect the message to EMAIL, using the account ID ACCOUNT as sender account. So far, you have to create a rule in the normal filtering engine to find out that number.</dd> 
<dt>set_tag TAG</dt> 
<dd>Apply tag TAG. TAG must exist.</dd> 
<dt>unset_tag TAG</dt> 
<dd>Unset tag TAG.</dd> 
<dt>clear_tags</dt> 
<dd>Clear all tags.</dd>
</dl> <h3>Fun stuff</h3>
<p><i>Functions</i></p>
<dl> 
<dt>header ARG</dt> 
 
<dt>header</dt> 
<dd>If ARG is not given, returns a list of all header field names of the mail. <p>If ARG is given, returns 'undef' if the header field ARG does not exist in the email. Otherwise, it returns</p> </dd>
</dl> <dl> 
<dt>in scalar context</dt> 
<dd>The value of the header field ARG.</dd> 
<dt>in list context</dt> 
<dd>A list of all available header field values. This is useful if a header field occurs more than once in an email (eg the Received - header).</dd>
</dl> <p>The header field &quot;References&quot; forms a special case. In a scalar context, it returns the first reference. In a list context, it returns a list of all references.</p> <dl> 
<dt>body</dt> 
<dd>Returns the email body in a scalar.</dd> 
<dt>filepath</dt> 
<dd>Returns the file and path of the email that is currently filtered (corresponds to the %F arguemnt in the 'test' rule).</dd> 
<dt>extract_addresses</dt> 
<dd>Extracts email addresses from a string and gives back a list of addresses found. Currently an email address is found using the regular expression '[-.+\w]+\@[-.+\w]+'. This will not find all valid email addresses. Feel free to send me a better regexp.</dd> 
<dt>move_to_trash</dt> 
<dd>Move the email message to default trash folder. <p>This is a <i>final</i> rule.</p> </dd> 
<dt>abort</dt> 
<dd>Stop Perl script at this point. <p>In contrast to 'stop', this is a <i>final</i> rule.</p> </dd> 
<dt>addr_in_addressbook EMAIL, ADDRESSBOOK</dt> 
 
<dt>addr_in_addressbook EMAIL</dt> 
<dd>Returns a true value if the email address EMAIL is in the addressbook with the name ADDRESSBOOK. If ADDRESSBOOK is not given, returns true if the email address is in any addressbook.</dd> 
<dt>from_in_addressbook ADDRESSBOOK</dt> 
 
<dt>from_in_addressbook</dt> 
<dd>Checks if the email address found in the From-header is in addressbook ADDRESSBOOK (or any, if omitted). It is implemented as  <pre> my ($from) = extract_addresses(header(&quot;from&quot;));
 return 0 unless $from;
 return addr_in_addressbook($from,@_);
    </pre> <p>so the same restrictions as to extract_addresses apply.</p> </dd> 
<dt>get_attribute_value EMAIL, ATTRIBUTE, ADDRESSBOOK</dt> 
 
<dt>get_attribute_value EMAIL, ATTRIBUTE</dt> 
<dd>Looks through the addressbook ADDRESSBOOK (or all addressbooks, if omitted) for a contact with the an email address EMAIL. If found, the function checks if this contact has a user attribute with name ATTRIBUTE. It returns the value of this attribute, or an empty string if it was not found. As usual, 'undef' is returned if an error occurred.</dd> 
<dt>SA_is_spam</dt> 
<dd>Is an alias to <p>not test 'spamc -c &lt; %F &gt; /dev/null'</p> </dd> 
<dt>exit</dt> 
<dd>Has been redefined to be an alias to 'stop'. You shouldn't use Perl's own 'exit' command, since it would exit Claws Mail.</dd> 
<dt>manual</dt> 
<dd>Returns a true value if the filter script was invoked manually, that is, via the Tools menu.</dd> 
<dt>make_sure_folder_exists IDENTIFIER</dt> 
<dd>Returns a true value if the folder with id IDENTIFIER (e.g. #mh/Mail/foo/bar) exists or could be created.</dd> 
<dt>make_sure_tag_exists TAG</dt> 
<dd>Returns a true value if the tag TAG exists or could be created.</dd> 
<dt>filter_log SECTION, TEXT</dt> 
 
<dt>filter_log TEXT</dt> 
<dd>Writes TEXT to the filter logfile. SECTION can be any of</dd>
</dl> <ul> <li>&quot;LOG_MANUAL&quot;</li> <li>&quot;LOG_MATCH&quot;</li> <li>&quot;LOG_ACTION&quot;</li>
</ul> <p>If the SECTION is omitted, &quot;LOG_MANUAL&quot; is assumed.</p> <dl> 
<dt>filter_log_verbosity VERBOSITY</dt> 
 
<dt>filter_log_verbosity</dt> 
<dd>Changes the filter log verbosity for the current mail. VERBOSITY must be any of</dd>
</dl> <dl> 
<dt>0</dt> 
<dd>Be silent</dd> 
<dt>1</dt> 
<dd>Log MANUAL type</dd> 
<dt>2</dt> 
<dd>Log Action type</dd> 
<dt>3</dt> 
<dd>Log MATCH type</dd>
</dl> <p>For the meaning of those numbers, read section &quot;LOGGING&quot;. If VERBOSITY is omitted, the filter logfile verbosity is not changed.</p>
<p>This function returns the filter_log_verbosity number before the change (if any).</p> <p><i>Variables</i></p>
<dl> 
<dt>$permanent</dt> 
<dd>This scalar keeps its value between filtered mail messages. On plugin start, it is initialized to the empty string.</dd>
</dl> <h2>LOGGING</h2>
<p>To keep track of what has been done to the mails while filtering, the plugin supports logging. Three verbosity levels are recognized:</p>
<dl> 
<dt>0</dt> 
<dd>logging disabled</dd> 
<dt>1</dt> 
<dd>log only manual messages, that is, messages introduced by the &quot;filter_log&quot; command in filter scripts</dd> 
<dt>2</dt> 
<dd>log manual messages and filter actions</dd> 
<dt>3</dt> 
<dd>log manual messages, filter actions and filter matches</dd>
</dl>
<p>The messages are logged in Claws Mail' log window. The default log level is 2. Log level 3 is not recommended, because the matcher functions log a message if they succeeded, and thus, if you have negative checks, you'll get confusing entries. If you want to keep track of matching, do it manually, using &quot;filter_log&quot;, or do it by temporary enabling matcher logging using &quot;filter_log_verbosity&quot;.</p>
<p>The first time you unload this plugin (or shut down Claws Mail), a section called <b>[PerlPlugin]</b> will be created in Claws Mail' configuration file <b>clawsrc</b>, containing one variable:</p>

<pre> * filter_log_verbosity
</pre>
<p>If you want to change the default behaviour, you can edit this line. Make sure Claws Mail is not running while you do this.</p>
<p>It will be possible to access these setting via the GUI, as soon as I find the time to write a corresponding GTK plugin, or somebody else is interested in contributing that.</p> <h2>EXAMPLE</h2>
<p>This section lists a small example of a Perl script file. I'm sure you get the idea..</p>

<pre> #-8&lt;----------------------------------------------------
 # -*- perl -*-
 # local functions
 # Learn ham messages, and move them to specified folder. This is
 # useful for making sure a bayes filter sees ham as well.
 sub learn_and_move {
     execute('put command to learn ham here');
     move(@_);
 }
 # Two-stage spam filter. Every email that scores higher than 15
 # on SpamAssassin gets moved into the default trash folder.
 # All mails lower than that, but higher than SpamAssassin's
 # 'required_hits' go into  #mh/mail/Spam.
 sub spamcheck {
     my $surely_spam = 15;
     my $filepath = filepath;
     my $spamc = `spamc -c &lt; $filepath`;
     my ($value,$threshold) = ($spamc =~ m|([-.,0-9]+)/([-.,0-9]+)|);
     if($value &gt;= $surely_spam) {
        mark_as_read;
        move_to_trash;
     }
     if($value &gt;= $threshold) {mark_as_read; move '#mh/mail/Spam';}
 }
 # Perl script execution starts here.
 # Some specific sorting
 learn_and_move '#mh/mail/MailLists/Claws Mail/user'
   if matchcase('sender','claws-mail-users-admin@lists.sourceforge.net');
 learn_and_move '#mh/mail/MailLists/Sylpheed'
   if matchcase('list-id','sylpheed.good-day.net');
 # Implement incoming folders using addressbook
 # attributes. Target folders for specific email addresses are
 # stored directly in the addressbook. This way, if an email
 # address changes, we only have to update the addressbook, not
 # the filter rules! Besides that, we can greatly unclutter the
 # filter script.
 # get the email address in the from header
 my $fromheader = header &quot;from&quot;;
 my ($from) = extract_addresses $fromheader;
 # check if this email address has an associated attribute
 # called &quot;incoming_folder&quot;. If if has, the value of this
 # attribute is supposed to be the target folder.
 my $value = get_attribute_value $from, &quot;incoming_folder&quot;;
 learn_and_move($value) if $value;
 # An example of a whitelist: If the from-address is in my
 # &quot;office&quot; addressbook, move the mail to folder #mh/mail/office
 learn_and_move '#mh/mail/office' if from_in_addressbook(&quot;office&quot;);
 # If the from-address is in any other addressbook, move the
 # mail to folder #mh/mail/inbox/known
 learn_and_move '#mh/mail/inbox/known' if from_in_addressbook;
 # Feed the remaining mails through SpamAssassin.
 spamcheck;
 # mails that make it to the end of the script are passed on to
 # the internal filtering engine. If the internal rules don't say
 # otherwise, the mails end up in the default inbox.
 #-8&lt;----------------------------------------------------
</pre> <h2>BUGS</h2>
<ul> <li>Do <b>not</b> use this plugin together with other filtering plugins, especially the <b>Spamassassin</b> and <b>ClamAV</b> plugins. They are registered on the same hook and the order in which the plugins are executed is not guaranteed.</li> <li>The filter script is not (yet) updated automatically when a folder gets renamed. The same applies for folder names in addressbook user attributes.</li> <li>This plugin has only be tested with POP3 accounts. If you have experiences with IMAP or newsgroup accounts, drop me a message.</li> <li>Warning during compile time:  <pre> *** Warning: Linking the shared library perl_plugin.la against the
 *** static library
 /usr/lib/perl5/5.8.3/i586-linux-thread-multi/auto/DynaLoader/DynaLoader.a
 is not portable!
    </pre> <p>Ideas to solve this one are welcome :-)</p> </li>
</ul>
<p>Please report comments, suggestions and bugreports to the address given in the &quot;AUTHOR&quot; section of this document.</p> <h2>LICENSE and (no) WARRANTY</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see http://www.gnu.org/licenses/.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-claws-mail/">claws-mail</a></b>(1), <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Holger Berndt &lt;berndth@gmx.de&gt;</p>
