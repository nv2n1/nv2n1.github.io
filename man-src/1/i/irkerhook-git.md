---
title: "irkerhook-git(1)"
name: "irkerhook-git"
section: "1"
letter: "i"
url: "/docs/linux/man/1-irkerhook-git/"
description: "irkerhook – repository hook script issuing irker notifications"
---

<p>irkerhook – repository hook script issuing irker notifications</p> <h2>SYNOPSIS</h2>
<pre><code>irkerhook.py [-n] [-V] [[--variable=value...]] [[commit-id...]]</code></pre><h2>DESCRIPTION</h2>
<p>irkerhook.py is a Python script intended to be called from the post-commit hook of a version-control repository. Its job is to collect information about the commit that fired the hook (and possibly preferences set by the repository owner) and ship that information to an instance of irkerd for forwarding to various announcement channels.</p>
<p>The proper invocation and behavior of irkerhook.py varies depending on which VCS (version-control system) is calling it. There are four different places from which it may extract information:</p>

<p>1.Calls to VCS utilities.</p>

<p>2.In VCSes like git that support user-settable configuration variables, variables with the prefix &quot;irker.&quot;.</p>

<p>3.In other VCSes, a configuration file, &quot;irker.conf&quot;, in the repository's internals directory.</p>

<p>4.Command-line arguments of the form --variable=value.</p>
<p>The following variables are general to all supported VCSes:</p>
<p>project</p>
<p>The name of the project. Should be a relatively short identifier; will usually appear at the very beginning of a notification.</p>
<p>repo</p>
<p>The name of the repository top-level directory. If not specified, defaults to a lowercased copy of the project name.</p>
<p>channels</p>
<p>An IRC channel URL, or comma-separated list of same, identifying channels to which notifications are to be sent. If not specified, the default is the freenode #commits channel.</p>
<p>server</p>
<p>The host on which the notification-relaying irker daemon is expected to reside. Defaults to &quot;localhost&quot;.</p>
<p>email</p>
<p>If set, use email for communication rather than TCP or UDP. The value is used as the target mail address.</p>
<p>tcp</p>
<p>If &quot;true&quot;, use TCP for communication; if &quot;false&quot;, use UDP. Defaults to &quot;false&quot;.</p>
<p>urlprefix</p>
<p>Changeset URL prefix for your repo. When the commit ID is appended to this, it should point at a CGI that will display the commit through cgit, gitweb or something similar. The defaults will probably work if you have a typical gitweb/cgit setup.</p><p>If the value of this variable is &quot;None&quot;, generation of the URL field in commit notifications will be suppressed. Other magic values are &quot;cgit&quot;, &quot;gitweb&quot;, and &quot;viewcvs&quot;, which expand to URL templates that will usually work with those systems.</p>
<p>The magic cookies &quot;%(host)s&quot; and %(repo)s&quot; may occur in this URL. The former is expanded to the FQDN of the host on which irkerhook.py is running; the latter is expanded to the value of the &quot;repo&quot; variable.</p> <p>tinyifier</p>
<p>URL template pointing to a service for compressing URLs so they will take up less space in the notification line. If the value of this variable is &quot;None&quot;, no compression will be attempted.</p>
<p>color</p>
<p>If &quot;mIRC&quot;, highlight notification fields with mIRC color codes. If &quot;ANSI&quot;, highlight notification fields with ANSI color escape sequences. Defaults to &quot;none&quot; (no colors). ANSI codes are supported in Chatzilla, irssi, ircle, and BitchX; mIRC codes only are recognized in mIRC, XChat, KVirc, Konversation, or weechat.</p><p>Note: if you turn this on and notifications stop appearing on your channel, you need to turn off IRC's color filter on that channel. To do this you will need op privileges; issue the command &quot;/mode &lt;channel&gt; -c&quot; with &lt;channel&gt; replaced by your channel name. You may need to first issue the command &quot;/msg chanserv set &lt;channel&gt; MLOCK +nt-slk&quot;.</p> <p>maxchannels</p>
<p>Interpreted as an integer. If not zero, limits the number of channels the hook will interpret from the &quot;channels&quot; variable.</p><p>This variable cannot be set through VCS configuration variables or irker.conf; it can only be set with a command-line argument. Thus, on a forge site in which repository owners are not allowed to modify their post-commit scripts, a site administrator can set it to prevent shotgun spamming by malicious project owners. Setting it to a value less than 2, however, would probably be unwise.</p> <p>cialike</p>
<p>If not empty and not &quot;None&quot; (the default), this emulates the old CIA behavior of dropping long lists of files in favor of a summary of the form (N files in M directories). The value must be numeric giving a threshold value for the length of the file list in characters.</p>
<p>template</p>
<p>Set the template used to generate notification messages. Only available in VCses with config variables; presently this means git or hg. All basic commit and extractor fields, including color switches, are available as %() substitutions.</p>
<p>irkerhook.py will run under both python 2 and python 3, but it does not support mercurial repositories under python 3 yet.</p> <h3>git</h3>
<p>Under git, the normal way to invoke this hook (from within the update hook) passes it a refname followed by a list of commits. Because <b>git rev-list</b> normally lists from most recent to oldest, you'll want to use --reverse to make notifications be omitted in chronological order. In a normal update script, the invocation should look like this</p>
 <pre>refname=$1
old=$2
new=$3
irkerhook.py --refname=${refname} $(git rev-list --reverse ${old}..${new})</pre> <p>except that you'll need an absolute path for irkerhook.py.</p>
<p>For testing purposes and backward compatibility, if you invoke irkerhook.py with no arguments (as in a post-commit hook) it will behave as though it had been called like this:</p>
 <pre>irkerhook.py --refname=refs/heads/master HEAD</pre> <p>However, this will not give the right result when you push to a non-default branch of a bare repo.</p>
<p>A typical way to install this hook is actually in the post-receive hook, because it gets all the necessary details and will not abort the push on failure. Use the following script:</p>
 <pre>#!/bin/sh
echo &quot;sending IRC notification&quot;
while read old new refname; do
    irkerhook --refname=${refname} $(git rev-list --reverse ${old}..${new})
done</pre> <p>For convenience, this is implemented by the irkerhook-git helper script. This script will complain about some common configuration isssues. For simplicity, irkerhook-git does not support all the options of irkerhook.py, and is thus not suitable for all applications.</p>
<p>Preferences may be set in the repo config file in an [irker] section. Here is an example of what that can look like:</p>
 <pre>[irker]
    project = gpsd
    color = ANSI
    channels = irc://chat.freenode.net/gpsd,irc://chat.freenode.net/commits</pre> <p>You should not set the &quot;repository&quot; variable (an equivalent will be computed). No attempt is made to interpret an irker.conf file.</p>
<p>The default value of the &quot;project&quot; variable is the basename of the repository directory. The default value of the &quot;urlprefix&quot; variable is &quot;cgit&quot;.</p>
<p>There is one git-specific variable, &quot;revformat&quot;, controlling the format of the commit identifier in a notification. It may have the following values:</p>
<p>raw</p>
<p>full hex ID of commit</p>
<p>short</p>
<p>first 12 chars of hex ID</p>
<p>describe</p>
<p>describe relative to last tag, falling back to short</p>
<p>The default is 'describe'.</p> <h3>Subversion</h3>
<p>Under Subversion, irkerhook.py accepts a --repository option with value (the absolute pathname of the Subversion repository) and a commit argument (the numeric revision level of the commit). The defaults are the current working directory and HEAD, respectively.</p>
<p>Note, however, that you <i>cannot</i> default the repository argument inside a Subversion post-commit hook; this is because of a limitation of Subversion, which is that getting the current directory is not reliable inside these hooks. Instead, the values must be the two arguments that Subversion passes to that hook as arguments. Thus, a typical invocation in the post-commit script will look like this:</p>
 <pre>REPO=$1
REV=$2
irkerhook.py --repository=$REPO $REV</pre> <p>Other --variable=value settings may also be given on the command line, and will override any settings in an irker.conf file.</p>
<p>The default for the project variable is the basename of the repository. The default value of the &quot;urlprefix&quot; variable is &quot;viewcvs&quot;.</p>
<p>If an irker.conf file exists in the repository root directory (not the checkout directory but where internals such as the &quot;format&quot; file live) the hook will interpret variable settings from it. Here is an example of what such a file might look like:</p>
 <pre># irkerhook variable settings for the irker project
project = irker
channels  = irc://chat.freenode/irker,irc://chat.freenode/commits
tcp = false</pre> <p>Don't set the &quot;repository&quot; or &quot;commit&quot; variables in this file; that would have unhappy results.</p>
<p>There are no Subversion-specific variables.</p> <h3>Mercurial</h3>
<p>Under Mercurial, irkerhook.py can be invoked in two ways: either as a Python hook (preferred) or as a script.</p>
<p>To call it as a Python hook, add the collowing to the &quot;commit&quot; or &quot;incoming&quot; hook declaration in your Mercurial repository:</p>
 <pre>[hooks]
	incoming.irker = python:/path/to/irkerhook.py:hg_hook</pre> <p>When called as a script, the hook accepts a --repository option with value (the absolute pathname of the Mercurial repository) and can take a commit argument (the Mercurial hash ID of the commit or a reference to it). The default for the repository argument is the current directory. The default commit argument is '-1', designating the current tip commit.</p>
<p>As for git, in both cases all variables may be set in the repo hgrc file in an [irker] section. Command-line variable=value arguments are accepted but not required for script invocation. No attempt is made to interpret an irker.conf file.</p>
<p>The default value of the &quot;project&quot; variable is the basename of the repository directory. The default value of the &quot;urlprefix&quot; variable is the value of the &quot;web.baseurl&quot; config value, if it exists.</p> <h3>Filtering</h3>
<p>It is possible to filter commits before sending them to irkerd.</p>
<p>You have to specify the <b>filtercmd</b> option, which will be the command irkerhook.py will run. This command should accept one arguments, which is a JSON representation of commit and extractor metadata (including the channels variable). The command should emit to standard output a JSON representation of (possibly altered) metadata.</p>
<p>Below is an example filter:</p>
 <pre>#!/usr/bin/env python3
# This is a trivial example of a metadata filter.
# All it does is change the name of the commit's author.
# 
import sys, json
metadata = json.loads(sys.argv[1])
metadata['author'] = &quot;The Great and Powerful Oz&quot;
print(json.dumps(metadata))
# end</pre> <p>Standard error is available to the hook for progress and error messages.</p> <h2>OPTIONS</h2>
<p>irkerhook.py takes the following options:</p>
<p>-n</p>
<p>Suppress transmission to a daemon. Instead, dump the generated JSON request to standard output. Useful for debugging.</p>
<p>-V</p>
<p>Write the program version to stdout and terminate.</p> <h2>SEE ALSO</h2>
<p><b>irkerd</b>(8),</p> <h2>AUTHOR</h2>
<p>Eric S. Raymond &lt;esr@snark.thyrsus.com&gt;. See the project page at <b>http://www.catb.org/~esr/irker</b> for updates and other resources.</p>
