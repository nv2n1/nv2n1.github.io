---
title: "App::KGB::Client::CVS(3)"
name: "app-kgb-client-cvs"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-kgb-client-cvs/"
description: "App::KGB::Client::CVS – KGB interface to CVS"
---

<p>App::KGB::Client::CVS – KGB interface to CVS</p> <h2>SYNOPSIS</h2>
<pre><code>    use App::KGB::Client::CVS;
    my $client = App::KGB::Client::CVS(
        # common App::KGB::Client parameters
        repo_id =&gt; 'my-repo',
        ...
        # CVS-specific
        cvs_root  =&gt; $ENV{CVSROOT},
        author    =&gt; $ENV{USER},
        directory =&gt; 'module/dir',
    );
    $client-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p><b>App::KGB::Client::CVS</b> provides CVS-specific retrieval of commits and changes for App::KGB::Client.</p> <h2>CONSTRUCTOR</h2> <h3><b>new</b> ( { initializers } )</h3>
<p>Standard constructor. Accepts inline hash with initial field values.</p> <h2>FIELDS</h2>
<p>App:KGB::Client::CVS defines the following additional fields:</p>
<dl> 
<dt><b>cvs_root</b> (<b>mandatory</b>)</dt> 
<dd>Physical path to the CVS root directory.</dd> 
<dt><b>author</b></dt> 
<dd>The user name of the commit author.</dd> 
<dt><b>directory</b></dt> 
<dd>Relative (to CVS root) path to the directory this change is in. <p>As a convention, the first path member is taken as a module.</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>describe_commit</dt> 
<dd>The first time this method is called, it parses STDIN and determines commit contents, returning an instance of App::KGB::Commit class describing the commit. <p>All subsequential invocations return <b>undef</b>.</p> </dd>
</dl>
