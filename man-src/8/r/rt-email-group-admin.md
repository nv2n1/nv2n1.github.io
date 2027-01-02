---
title: "rt-email-group-admin(8)"
name: "rt-email-group-admin"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rt-email-group-admin/"
description: "rt-email-group-admin – Command line tool for administrating NotifyGroup actions"
---

<p>rt-email-group-admin – Command line tool for administrating NotifyGroup actions</p> <h2>SYNOPSIS</h2>
<pre><code>    rt-email-group-admin --list
    rt-email-group-admin --create 'Notify foo team' --group Foo
    rt-email-group-admin --create 'Notify foo team as comment' --comment --group Foo
    rt-email-group-admin --create 'Notify group Foo and Bar' --group Foo --group Bar
    rt-email-group-admin --create 'Notify user foo@bar.com' --user foo@bar.com
    rt-email-group-admin --create 'Notify VIPs' --user vip1@bar.com
    rt-email-group-admin --add 'Notify VIPs' --user vip2@bar.com --group vip1 --user vip3@foo.com
    rt-email-group-admin --rename 'Notify VIPs' --newname 'Inform VIPs'
    rt-email-group-admin --switch 'Notify VIPs'
    rt-email-group-admin --delete 'Notify user foo@bar.com'</code></pre><h2>DESCRIPTION</h2>
<p>This script list, create, modify or delete scrip actions in the RT DB. Once you've created an action you can use it in a scrip.</p>
<p>For example you can create the following action using this script:</p>

<pre>    rt-email-group-admin --create 'Notify developers' --group 'Development Team'
</pre>
<p>Then you can add the following scrip to your Bugs queue:</p>

<pre>    Condition: On Create
    Action:    Notify developers
    Template:  Transaction
    Stage:     TransactionCreate
</pre>
<p>Your development team will be notified on every new ticket in the queue.</p> <h2>USAGE</h2>
<p>rt-email-group-admin --COMMAND ARGS</p> <h2>COMMANDS</h2> <h3>list</h3>
<p>Lists actions and its descriptions.</p> <h3>create NAME [--comment] [--group GNAME] [--user NAME-OR-EMAIL]</h3>
<p>Creates new action with NAME and adds users and/or groups to its recipient list. Would be notify as comment if --comment specified. The user, if specified, will be auto-created if necessary.</p> <h3>add NAME [--group GNAME] [--user NAME-OR-EMAIL]</h3>
<p>Adds groups and/or users to recipients of the action NAME. The user, if specified, will be auto-created if necessary.</p> <h3>delete NAME</h3>
<p>Deletes action NAME if scrips doesn't use it.</p> <h3>switch NAME</h3>
<p>Switch action NAME from notify as correspondence to comment and back.</p> <h3>rename NAME --newname NEWNAME</h3>
<p>Renames action NAME to NEWNAME.</p> <h3>NOTES</h3>
<p>If command has option --group or --user then you can use it more then once, if other is not specified.</p> <h2>AUTHOR</h2>
<p>Ruslan U. Zakirov &lt;ruz@bestpractical.com&gt;</p> <h2>SEE ALSO</h2>
<p>RT::Action::NotifyGroup, RT::Action::NotifyGroupAsComment</p>
