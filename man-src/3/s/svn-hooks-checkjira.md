---
title: "SVN::Hooks::CheckJira(3)"
name: "svn-hooks-checkjira"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svn-hooks-checkjira/"
description: "SVN::Hooks::CheckJira – Integrate Subversion with the JIRA ticketing system."
---

<p>SVN::Hooks::CheckJira – Integrate Subversion with the JIRA ticketing system.</p> <h2>VERSION</h2>
<p>version 1.36</p> <h2>DESCRIPTION</h2>
<p>This SVN::Hooks plugin requires that any Subversion commits affecting some parts of the repository structure must make reference to valid JIRA issues in the commit log message. JIRA issues are referenced by their keys which consists of a sequence of uppercase letters separated by an hyfen from a sequence of digits. E.g., CDS-123, RT-1, and SVN-97.</p>
<p>It's active in the &quot;pre-commit&quot; and/or the &quot;post-commit&quot; hook.</p>
<p>It's configured by the following directives.</p> <h3>CHECK_JIRA_CONFIG(BASEURL, LOGIN, PASSWORD [, REGEXP [, REGEXP]])</h3>
<p>This directive specifies how to connect and to authenticate to the JIRA server. BASEURL is the base URL of the JIRA server, usually, something like &quot;http://jira.example.com/jira&quot;. LOGIN and PASSWORD are the credentials of a JIRA user who has browsing rights to the JIRA projects that will be referenced in the commit logs.</p>
<p>The fourth argument is an optional qr/Regexp/ object. It will be used to match against the commit logs in order to extract the list of JIRA issue keys. By default, the JIRA keys are looked for in the whole commit log, which is equivalent to qr/(.*)/. Sometimes this can be suboptimal because the user can introduce in the message some text that inadvertently looks like a JIRA issue key without being so. With this argument, the log message is matched against the REGEXP and only the first matched group (i.e., the part of the message captured by the first parenthesis ($1)) is used to look for JIRA issue keys.</p>
<p>The fifth argument is another optional qr/Regexp/ object. It is used to match JIRA project keys, which match qr/[A-Z]{2,}/ by default. However, since you can specify different patterns for JIRA project keys (&lt;http://confluence.atlassian.com/display/JIRA/Configuring+Project+Keys&gt;), you need to be able to specify this here too.</p>
<p>The JIRA issue keys are extracted from the commit log (or the part of it specified by the REGEXP) with the following pattern: &quot;qr/\b([A-Z]+-\d+)\b/g&quot;;</p> <h3>CHECK_JIRA(REGEXP =&gt; {OPT =&gt; VALUE, ...})</h3>
<p>This directive tells how each part of the repository structure must be integrated with JIRA.</p>
<p>During a commit, all files being changed are tested against the REGEXP of each CHECK_JIRA directive, in the order that they were called. If at least one changed file matches a regexp, the issues cited in the commit log are checked against their current status on JIRA according to the options specified after the REGEXP.</p>
<p>The available options are the following:</p>
<dl> 
<dt>projects =&gt; 'PROJKEYS'</dt> 
<dd>By default, the committer can reference any JIRA issue in the commit log. You can restrict the allowed keys to a set of JIRA projects by specifying a comma-separated list of project keys to this option.</dd> 
<dt>require =&gt; [01]</dt> 
<dd>By default, the log must reference at least one JIRA issue. You can make the reference optional by passing a false value to this option.</dd> 
<dt>valid =&gt; [01]</dt> 
<dd>By default, every issue referenced must be valid, i.e., it must exist on the JIRA server. You can relax this requirement by passing a false value to this option. (Why would you want to do that, though?)</dd> 
<dt>unresolved =&gt; [01]</dt> 
<dd>By default, every issue referenced must be unresolved, i.e., it must not have a resolution. You can relax this requirement by passing a false value to this option.</dd> 
<dt>by_assignee =&gt; [01]</dt> 
<dd>By default, the committer can reference any valid JIRA issue. Passing a true value to this option you require that the committer can only reference issues to which she is the current assignee.</dd> 
<dt>check_one =&gt; CODE-REF</dt> 
<dd>If the above checks aren't enough you can pass a code reference (subroutine) to this option. The subroutine will be called once for each referenced issue with three arguments:</dd>
</dl> <dl> 
<dt>the JIRA::REST object used to talk to the JIRA server.</dt> 
<dd>Note that up to version 1.26 of SVN::Hooks::CheckJira this used to be a JIRA::Client object, which uses JIRA's SOAP API which was deprecated on JIRA 6.0 and won't be available anymore on JIRA 7.0. <p>If you have code relying on the JIRA::Client module you're advised to rewrite it using the JIRA::REST module. As a stopgap measure you can disregard the JIRA::REST object and create your own JIRA::Client object. For this you only need the three arguments you've passed to the CHECK_JIRA_CONFIG directive.</p> </dd> 
<dt>the hash representing the issue.</dt> 
 
<dt>the SVN::Look object used to grok information about the commit.</dt> 

</dl> <p>The subroutine must simply return with no value to indicate success and must die to indicate failure.</p>
<p>Plese, read the JIRA::REST and SVN::Look modules documentation to understand how to use these objects.</p> <dl> 
<dt>check_all =&gt; CODE-REF</dt> 
<dd>Sometimes checking each issue separatelly isn't enough. You may want to check some relation among all the referenced issues. In this case, pass a code reference to this option. It will be called once for the commit. Its first argument is the JIRA::REST object used to talk to the JIRA server. The following arguments are references to hashes representing every referenced issue. The last argument is the SVN::Look object used to grok information about the commit. The subroutine must simply return with no value to indicate success and must die to indicate failure.</dd> 
<dt>check_all_svnlook =&gt; CODE-REF</dt> 
<dd>This check is the same as the previous one, except that the first argument passed to the routine is the SVN::Look object used to grok information about the commit. The rest of the arguments are the same.</dd> 
<dt>post_action =&gt; CODE-REF</dt> 
<dd>This is not a check, but an opportunity to perform some action after a successful commit. The code reference passed will be called once during the post-commit hook phase. Its first argument is the JIRA::REST object used to talk to the JIRA server. The second argument is the SVN::Look object that can be used to inspect all the information about the commit proper. The following arguments are the JIRA keys mentioned in the commit log message. The value returned by the routine, if any, is ignored.</dd> 
<dt>exclude =&gt; REGEXP</dt> 
<dd>Normally you specify a CHECK_JIRA with a regex matching a root directory in the repository hierarchy. Sometimes you need to specify some subparts of that root directory that shouldn't be treated by this CHECK_JIRA directive. You can use this option to specify these exclusions by means of another regex.</dd>
</dl>
<p>You can set defaults for these options using a CHECK_JIRA directive with the string 'default' as a first argument, instead of a qr/Regexp/.</p>

<pre>    # Set some defaults
    CHECK_JIRA(default =&gt; {
        projects    =&gt; 'CDS,TST',
        by_assignee =&gt; 1,
    });
    # Check if some commits are scheduled, i.e., if they reference
    # JIRA issues that have at least one fix version.
    sub is_scheduled {
        my ($jira, $issue, $svnlook) = @_;
        return scalar @{$issue-&gt;{fixVersions}};
    }
    CHECK_JIRA(qr/^(trunk|branches/fix)/ =&gt; {
        check_one   =&gt; \&amp;is_scheduled,
    });
</pre>
<p>Note that you need to call CHECK_JIRA at least once with a qr/Regexp/ in order to trigger the checks. A call for ('default' doesn't count. If you want to change defaults and force checks for every commit, do this:</p>

<pre>    CHECK_JIRA(default =&gt; {projects =&gt; 'CDS'});
    CHECK_JIRA(qr/./);
</pre>
<p>The 'post_action' pseudo-check can be used to interact with the JIRA server after a successful commit. For instance, you may want to add a comment to each referred issue like this:</p>

<pre>    # This routine returns a closure that can be passed to
    # post_action.  The closure receives a string to be added as a
    # comment to each issue referred to by the commit message. The
    # commit info can be interpolated inside the comment using the
    # SVN::Look method names inside angle brackets.
    sub add_comment {
        my ($format) = @_;
        return sub {
            my ($jira, $svnlook, @keys) = @_;
            # Substitute keywords in the input comment with calls
            # into the $svnlook reference
            $format =~ s/\{(\w+)\}/&quot;\$svnlook-&gt;$1()&quot;/eeg;
            for my $key (@keys) {
                $jira-&gt;POST(&quot;/issue/$key/comment&quot;, undef, { body =&gt; $format });
            }
        }
    }
    CHECK_JIRA(qr/./ =&gt; {
        post_action =&gt; add_comment(&quot;Subversion Commit r{rev} by {author} on {date}\n{log_msg}&quot;)
    });
</pre>
<p>You can use a generic CHECK_JIRA excluding specific directories from it using the &quot;exclude&quot; option like this:</p>

<pre>    CHECK_JIRA(qr:^(trunk|branches/[^/]): =&gt; {
        exclude =&gt; qr:/documentation/:,
        # other options...
    });
</pre> <h3>CHECK_JIRA_DISABLE</h3>
<p>This directive globally disables all CHECK_JIRA directives. It's useful, for instance, when your JIRA server must be taken down for maintenance and you don't want to reject Subversion commits in this period.</p> <h2>SEE ALSO</h2>
<ul> <li>JIRA::REST</li> <li>JIRA::Client</li> <li>JIRA SOAP API deprecation notice &lt;https://developer.atlassian.com/display/JIRADEV/SOAP+and+XML-RPC+API+Deprecated+in+JIRA+6.0&gt;</li>
</ul> <h2>AUTHOR</h2>
<p>Gustavo L. de M. Chaves &lt;gnustavo@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by CPqD &lt;www.cpqd.com.br&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
