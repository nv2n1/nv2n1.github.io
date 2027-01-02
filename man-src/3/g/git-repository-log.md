---
title: "Git::Repository::Log(3)"
name: "git-repository-log"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-repository-log/"
description: "Git::Repository::Log – Class representing git log data"
---

<p>Git::Repository::Log – Class representing git log data</p> <h2>SYNOPSIS</h2>
<pre><code>    # load the Log plugin
    use Git::Repository 'Log';
    # get the log for last commit
    my ($log) = Git::Repository-&gt;log( '-1' );
    # get the author's email
    print my $email = $log-&gt;author_email;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Git::Repository::Log&quot; is a class whose instances represent log items from a <b>git log</b> stream.</p> <h2>CONSTRUCTOR</h2>
<p>This method shouldn't be used directly. Git::Repository::Log::Iterator should be the preferred way to create &quot;Git::Repository::Log&quot; objects.</p> <h3>new</h3>
<p>Create a new &quot;Git::Repository::Log&quot; instance, using the list of key/values passed as parameters. The supported keys are (from the output of &quot;git log --pretty=raw&quot;):</p>
<dl> 
<dt>commit</dt> 
<dd>The commit id (ignoring the extra information added by <i>--decorate</i>).</dd> 
<dt>tree</dt> 
<dd>The tree id.</dd> 
<dt>parent</dt> 
<dd>The parent list, separated by spaces.</dd> 
<dt>author</dt> 
<dd>The author information.</dd> 
<dt>committer</dt> 
<dd>The committer information.</dd> 
<dt>message</dt> 
<dd>The log message (including the 4-space indent normally output by <b>git log</b>).</dd> 
<dt>gpgsig</dt> 
<dd>The commit signature.</dd> 
<dt>mergetag</dt> 
<dd>The mergetag information.</dd> 
<dt>diff_from</dt> 
<dd>The commit from which the diff was taken. <p>This is the extra &quot;from&quot; information on the commit header that is added by <b>git</b> when the log contains a diff (using the &quot;-p&quot; or &quot;--name-status&quot; option). In this case, &quot;git log&quot; may show the same commit several times.</p> </dd> 
<dt>extra</dt> 
<dd>Any extra text that might be added by extra options passed to <b>git log</b> (e.g. &quot;-p&quot; or &quot;--name-status&quot;).</dd>
</dl>
<p>Note that since &quot;git tag --pretty=raw&quot; does not provide the &quot;encoding&quot; header (and provides the message properly decoded), this information will not be available via Git::Repository::Plugin::Log.</p> <h2>ACCESSORS</h2>
<p>The following accessors methods are recognized. They all return scalars, except for &quot;parent()&quot;, which returns a list.</p> <h3>Commit information</h3>
<dl> 
<dt>commit</dt> 
 
<dt>tree</dt> 
 
<dt>parent</dt> 

</dl> <h3>Author and committer information</h3>
<dl> 
<dt>author</dt> 
 
<dt>committer</dt> 
<dd>The original author/committer line</dd> 
<dt>author_name</dt> 
 
<dt>committer_name</dt> 
 
<dt>author_email</dt> 
 
<dt>committer_email</dt> 

</dl> <h3>Date information</h3>
<dl> 
<dt>author_gmtime</dt> 
 
<dt>committer_gmtime</dt> 
 
<dt>author_localtime</dt> 
 
<dt>committer_localtime</dt> 
 
<dt>author_tz</dt> 
 
<dt>committer_tz</dt> 

</dl> <h3>Log information</h3>
<dl> 
<dt>raw_message</dt> 
<dd>The log message with the 4-space indent output by <b>git log</b>.</dd> 
<dt>message</dt> 
<dd>The unindented version of the log message.</dd> 
<dt>subject</dt> 
 
<dt>body</dt> 

</dl> <h3>Signature-related information</h3>
<dl> 
<dt>gpgsig</dt> 
 
<dt>mergetag</dt> 

</dl> <h3>Extra information</h3>
<dl> 
<dt>extra</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright 2010-2016 Philippe Bruhat (BooK), all rights reserved.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
