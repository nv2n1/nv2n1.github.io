---
title: "App::KGB::Client::Subversion(3)"
name: "app-kgb-client-subversion"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-kgb-client-subversion/"
description: "App::KGB::Client::Subversion – KGB interface to Subversion"
---

<p>App::KGB::Client::Subversion – KGB interface to Subversion</p> <h2>SYNOPSIS</h2>
<pre><code>    use App::KGB::Client::Subversion;
    my $client = App::KGB::Client::Subversion(
        # common App::KGB::Client parameters
        repo_id =&gt; 'my-repo',
        ...
        # Subversion-specific
        repo_path   =&gt; '/svn/project',
        revision    =&gt; 42,
    );
    $client-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p><b>App::KGB::Client::Subversion</b> provides Subversion-specific retrieval of commits and changes for App::KGB::Client.</p> <h2>CONSTRUCTOR</h2> <h3><b>new</b> ( { initializers } )</h3>
<p>Standard constructor. Accepts inline hash with initial field values.</p> <h2>FIELDS</h2>
<p>App:KGB::Client::Subversion defines two additional fields:</p>
<dl> 
<dt><b>repo_path</b> (<b>mandatory</b>)</dt> 
<dd>Physical path to Subversion repository.</dd> 
<dt><b>revision</b></dt> 
<dd>The revision about which to notify. If omitted defaults to the last revision of the repository.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>describe_commit</dt> 
<dd>The first time this method is called, it retrieves commit number and repository path from command-line parameters and returns an instance of App::KGB::Commit class describing the commit. <p>All subsequential invocations return <b>undef</b>.</p> </dd>
</dl>
