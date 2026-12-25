---
title: "polkit(8)"
name: "polkit"
section: "8"
letter: "p"
url: "/docs/linux/man/8-polkit/"
description: "polkit – Authorization Manager"
---

<p>polkit – Authorization Manager</p> <h2>OVERVIEW</h2>
<p>polkit provides an authorization API intended to be used by privileged programs (“MECHANISMS”) offering service to unprivileged programs (“SUBJECTS”) often through some form of inter-process communication mechanism. In this scenario, the mechanism typically treats the subject as untrusted. For every request from a subject, the mechanism needs to determine if the request is authorized or if it should refuse to service the subject. Using the polkit APIs, a mechanism can offload this decision to a trusted party: The polkit authority.</p>
<p>The polkit authority is implemented as an system daemon, <b><a href="/docs/linux/man/8-polkitd/">polkitd</a></b>(8), which itself has little privilege as it is running as the <i>polkitd</i> system user. Mechanisms, subjects and authentication agents communicate with the authority using the system message bus.</p>
<p>In addition to acting as an authority, polkit allows users to obtain temporary authorization through authenticating either an administrative user or the owner of the session the client belongs to. This is useful for scenarios where a mechanism needs to verify that the operator of the system really is the user or really is an administrative user.</p> <h2>SYSTEM ARCHITECTURE</h2>
<p>The system architecture of polkit is comprised of the <i>Authority</i> (implemented as a service on the system message bus) and an <i>Authentication Agent</i> per user session (provided and started by the user's graphical environment). <i>Actions</i> are defined by applications. Vendors, sites and system administrators can control authorization policy through <i>Authorization Rules</i>.</p>

<p>[IMAGE][1]</p> <pre> +-------------------+
 |   Authentication  |
 |       Agent       |
 +-------------------+
 | libpolkit-agent-1 |
 +-------------------+
        ^                                  +---------+
        |                                  | Subject |
        +--------------+                   +---------+
                       |                        ^
                       |                        |
User Session           |                        |
=======================|========================|=============
System Context         |                        |
                       |                        |
                       |                    +---+
                       V                    |
                     /------------\         |
                     | System Bus |         |
                     \------------/         |
                       ^        ^           V
                       |        |      +---------------------+
        +--------------+        |      |      Mechanism      |
        |                       |      +---------------------+
        V                       +----&gt; | libpolkit-gobject-1 |
+------------------+                   +---------------------+
|    polkitd(8)    |
+------------------+
| org.freedesktop. |
|    PolicyKit1    |&lt;---------+
+------------------+          |
          ^                   |
          |            +--------------------------------------------+
          |            | /etc/polkit-1/actions/*.policy             |
          |            | /run/polkit-1/actions/*.policy             |
          |            | /usr/local/share/polkit-1/actions/*.policy |
          |            | /usr/share/polkit-1/actions/*.policy       |
          |            +--------------------------------------------+
          |
   +--------------------------------------------+
   | /etc/polkit-1/rules.d/*.rules              |
   | /run/polkit-1/rules.d/*.rules              |
   | /usr/local/share/polkit-1/rules.d/*.rules  |
   | /usr/share/polkit-1/rules.d/*.rules        |
   +--------------------------------------------+</pre> <p>For convenience, the libpolkit-gobject-1 library wraps the polkit D-Bus API and is usable from any C/C++ program as well as higher-level languages supporting <b>GObjectIntrospection</b>[2] such as JavaScript and Python. A mechanism can also use the D-Bus API or the <b><a href="/docs/linux/man/1-pkcheck/">pkcheck</a></b>(1) command to check authorizations. The libpolkit-agent-1 library provides an abstraction of the native authentication system, e.g. <b><a href="/docs/linux/man/8-pam/">pam</a></b>(8) and also facilities for registration and communication with the polkit D-Bus service.</p>
<p>See the <b>developer documentation</b>[3] for more information about writing polkit applications.</p> <h2>AUTHENTICATION AGENTS</h2>
<p>An authentication agent is used to make the user of a session prove that the user of the session really is the user (by authenticating as the user) or an administrative user (by authenticating as an administrator). In order to integrate well with the rest of the user session (e.g. match the look and feel), authentication agents are meant to be provided by the user session that the user uses. For example, an authentication agent may look like this:</p>

<p>[IMAGE][4]</p> <pre>+----------------------------------------------------------+
|                                                          |
|  [Icon]  Authentication required                         |
|                                                          |
|          Authentication is required to format INTEL      |
|          SSDSA2MH080G1GC (/dev/sda)                      |
|                                                          |
|          Administrator                                   |
|                                                          |
|          Password: [__________________________________]  |
|                                                          |
| [Cancel]                                  [Authenticate] |
+----------------------------------------------------------+</pre> <p>If the system is configured without a <i>root</i> account, it may prompt for a specific user designated as the administrative user:</p>

<p>[IMAGE][5]</p> <pre>+----------------------------------------------------------+
|                                                          |
|  [Icon]  Authentication required                         |
|                                                          |
|          Authentication is required to format INTEL      |
|          SSDSA2MH080G1GC (/dev/sda)                      |
|                                                          |
|          [Icon] David Zeuthen                            |
|                                                          |
|          Password: [__________________________________]  |
|                                                          |
| [Cancel]                                  [Authenticate] |
+----------------------------------------------------------+</pre> <p>Applications that do not run under a desktop environment (for example, if launched from an <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) login) may not have an authentication agent associated with them. Such applications may use the PolkitAgentTextListener type or the <b><a href="/docs/linux/man/1-pkttyagent/">pkttyagent</a></b>(1) helper so the user can authenticate using a textual interface.</p> <h2>DECLARING ACTIONS</h2>
<p>A mechanism needs to declare a set of <i>actions</i> in order to use polkit. Actions correspond to operations that clients can request the mechanism to carry out and are defined in XML files that the mechanism installs into the /usr/share/polkit-1/actions directory.</p>
<p>polkit actions are namespaced and can only contain the characters &quot;[A-Z][a-z][0-9].-&quot;, e.g. ASCII, digits, period and hyphen. Each XML file can contain more than one action but all actions need to be in the same namespace and the file needs to be named after the namespace and have the extension .policy.</p>
<p>The XML file must have the following doctype declaration</p>
 <pre>&lt;?xml version=&quot;1.0&quot; encoding=&quot;UTF-8&quot;?&gt;
&lt;!DOCTYPE policyconfig PUBLIC &quot;-//freedesktop//DTD polkit Policy Configuration 1.0//EN&quot;
&quot;http://www.freedesktop.org/software/polkit/policyconfig-1.dtd&quot;&gt;</pre> <p>The <i>policyconfig</i> element must be present exactly once. Elements that can be used inside <i>policyconfig</i> includes:</p>
<p><i>vendor</i></p>
<p>The name of the project or vendor that is supplying the actions in the XML document. Optional.</p>
<p><i>vendor_url</i></p>
<p>A URL to the project or vendor that is supplying the actions in the XML document. Optional.</p>
<p><i>icon_name</i></p>
<p>An icon representing the project or vendor that is supplying the actions in the XML document. The icon name must adhere to the <b>Freedesktop.org Icon Naming Specification</b>[6]. Optional.</p>
<p><i>action</i></p>
<p>Declares an action. The action name is specified using the id attribute and can only contain the characters &quot;[A-Z][a-z][0-9].- &quot;, e.g. ASCII, digits, period and hyphen.</p>
<p>Elements that can be used inside <i>action</i> include:</p>
<p><i>description</i></p>
<p>A human readable description of the action, e.g. “Install unsigned software”.</p>
<p><i>message</i></p>
<p>A human readable message displayed to the user when asking for credentials when authentication is needed, e.g. “Installing unsigned software requires authentication”.</p>
<p><i>defaults</i></p>
<p>This element is used to specify implicit authorizations for clients. Elements that can be used inside <i>defaults</i> include:</p><p><i>allow_any</i></p>
<p>Implicit authorizations that apply to any client. Optional.</p>
<p><i>allow_inactive</i></p>
<p>Implicit authorizations that apply to clients in inactive sessions on local consoles. Optional.</p>
<p><i>allow_active</i></p>
<p>Implicit authorizations that apply to clients in active sessions on local consoles. Optional.</p>
<p>Each of the <i>allow_any</i>, <i>allow_inactive</i> and <i>allow_active</i> elements can contain the following values:</p>
<p>no</p>
<p>Not authorized.</p>
<p>yes</p>
<p>Authorized.</p>
<p>auth_self</p>
<p>Authentication by the owner of the session that the client originates from is required. Note that this is not restrictive enough for most uses on multi-user systems; auth_admin* is generally recommended.</p>
<p>auth_admin</p>
<p>Authentication by an administrative user is required.</p>
<p>auth_self_keep</p>
<p>Like auth_self but the authorization is kept for a brief period (e.g. five minutes). The warning about auth_self above applies likewise.</p>
<p>auth_admin_keep</p>
<p>Like auth_admin but the authorization is kept for a brief period (e.g. five minutes).</p> <p><i>annotate</i></p>
<p>Used for annotating an action with a key/value pair. The key is specified using the key attribute and the value is specified using the value attribute. This element may appear zero or more times. See below for known annotations.</p>
<p><i>vendor</i></p>
<p>Used for overriding the vendor on a per-action basis. Optional.</p>
<p><i>vendor_url</i></p>
<p>Used for overriding the vendor URL on a per-action basis. Optional.</p>
<p><i>icon_name</i></p>
<p>Used for overriding the icon name on a per-action basis. Optional.</p>
<p>For localization, <i>description</i> and <i>message</i> elements may occur multiple times with different xml:lang attributes.</p>
<p>To list installed polkit actions, use the <b><a href="/docs/linux/man/1-pkaction/">pkaction</a></b>(1) command.</p> <h3>Known annotations</h3>
<p>The org.freedesktop.policykit.exec.path annotation is used by the <b>pkexec</b> program shipped with polkit - see the <b><a href="/docs/linux/man/1-pkexec/">pkexec</a></b>(1) man page for details.</p>
<p>The org.freedesktop.policykit.imply annotation (its value is a string containing a space-separated list of action identifiers) can be used to define <i>meta actions</i>. The way it works is that if a subject is authorized for an action with this annotation, then it is also authorized for any action specified by the annotation. A typical use of this annotation is when defining an UI shell with a single lock button that should unlock multiple actions from distinct mechanisms.</p>
<p>The org.freedesktop.policykit.owner annotation can be used to define a set of users who can query whether a client is authorized to perform this action. If this annotation is not specified, then only root can query whether a client running as a different user is authorized for an action. The value of this annotation is a string containing a space-separated list of PolkitIdentity entries, for example &quot;unix-user:42 unix-user:colord&quot;. A typical use of this annotation is for a daemon process that runs as a system user rather than root.</p> <h2>AUTHORIZATION RULES</h2>
<p><b>polkitd</b> reads .rules files from the following directories in this order:</p>

<p>•/etc/polkit-1/rules.d</p>

<p>•/run/polkit-1/rules.d</p>

<p>•/usr/local/share/polkit-1/rules.d</p>

<p>•/usr/share/polkit-1/rules.d</p>
<p>These directories are processed in lexical order based on the basename of each file. If there's a tie, files in directories earlier in the list are processed first. For example, for the following four files, the order is:</p>

<p>•/etc/polkit-1/rules.d/10-auth.rules</p>

<p>•/run/polkit-1/rules.d/10-auth.rules</p>

<p>•/usr/local/share/polkit-1/rules.d/10-auth.rules</p>

<p>•/usr/share/polkit-1/rules.d/10-auth.rules</p>
<p>All of these directories are monitored, so if a rules file is changed, added, or removed, existing rules are purged and all files are read and processed again. Rules files are written in the <b>JavaScript</b>[7] programming language and interface with <b>polkitd</b> through the global polkit object (of type <b>Polkit</b>).</p>
<p>While the JavaScript interpreter used in particular versions of polkit may support non-standard features (such as the <i>let</i> keyword), authorization rules must conform to <b>ECMA-262 edition 5</b>[8] (in other words, the JavaScript interpreter used may change in future versions of polkit).</p>
<p>Authorization rules are intended for two specific audiences</p>

<p>•System Administrators</p>

<p>•Special-purpose Operating Systems / Environments</p>
<p>and those audiences only. In particular, applications, mechanisms and general-purpose operating systems must never include any authorization rules.</p> <h3>The Polkit type</h3>
<p>The following methods are available on the polkit object:</p>
<p><b>void addRule(polkit.Result function(</b><i>action</i><b>, </b><i>subject</i><b>) {...});</b></p>
<p><b>void addAdminRule(string[] function(</b><i>action</i><b>, </b><i>subject</i><b>) {...});</b></p>
<p><b>void log(string </b><i>message</i><b>);</b></p>
<p><b>string spawn(string[] </b><i>argv</i><b>);</b></p>
<p>The <b>addRule()</b> method is used for adding a function that may be called whenever an authorization check for <i>action</i> and <i>subject</i> is performed. Functions are called in the order they have been added until one of the functions returns a value. Hence, to add an authorization rule that is processed before other rules, put it in a file in /etc/polkit-1/rules.d with a name that sorts before other rules files, for example 00-early-checks.rules. Each function should return a value from polkit.Result</p>
 <pre>polkit.Result = {
    NO              : &quot;no&quot;,
    YES             : &quot;yes&quot;,
    AUTH_SELF       : &quot;auth_self&quot;,
    AUTH_SELF_KEEP  : &quot;auth_self_keep&quot;,
    AUTH_ADMIN      : &quot;auth_admin&quot;,
    AUTH_ADMIN_KEEP : &quot;auth_admin_keep&quot;,
    NOT_HANDLED     : null
};</pre> <p>corresponding to the values that can be used as defaults. If the function returns <b>polkit.Result.NOT_HANDLED</b>, <b>null</b>, <b>undefined</b> or does not return a value at all, the next user function is tried.</p>
<p>Keep in mind that if <b>polkit.Result.AUTH_SELF_KEEP</b> or <b>polkit.Result.AUTH_ADMIN_KEEP</b> is returned, authorization checks for the same action identifier and subject will succeed (that is, return <b>polkit.Result.YES</b>) for the next brief period (e.g. five minutes) <i>even</i> if the variables passed along with the check are different. Therefore, if the result of an authorization rule depend on such variables, it should not use the <b>&quot;*_KEEP&quot;</b> constants (if similar functionality is required, the authorization rule can easily implement temporary authorizations using the <b></b><b>Date</b>[9] type for timestamps).</p>
<p>The <b>addAdminRule()</b> method is used for adding a function that may be called whenever administrator authentication is required. The function is used to specify what identities may be used for administrator authentication for the authorization check identified by <i>action</i> and <i>subject</i>. Functions added are called in the order they have been added until one of the functions returns a value. Each function should return an array of strings where each string is of the form &quot;unix-group:&lt;group&gt;&quot;, &quot;unix-netgroup:&lt;netgroup&gt;&quot; or &quot;unix-user:&lt;user&gt;&quot;. If the function returns <b>null</b>, <b>undefined</b> or does not return a value at all, the next function is tried.</p>
<p>There is no guarantee that a function registered with <b>addRule()</b> or <b>addAdminRule()</b> is ever called - for example an early rules file could register a function that always returns a value, hence ensuring that functions added later are never called.</p>
<p>If user-provided code takes a long time to execute, no exception will be thrown and the script will be killed right away (the current limit is 15 seconds). This is used to catch runaway scripts.</p>
<p>The <b>spawn()</b> method spawns an external helper identified by the argument vector <i>argv</i> and waits for it to terminate. If an error occurs or the helper doesn't exit normally with exit code 0, an exception is thrown. If the helper does not exit within 10 seconds, it is killed. Otherwise, the program's <i>standard output</i> is returned as a string. The <b>spawn()</b> method should be used sparingly as helpers may take a very long or indeterminate amount of time to complete and no other authorization check can be handled while the helper is running. Note that the spawned programs will run as the unprivileged <i>polkitd</i> system user.</p>
<p>The <b>log()</b> method writes the given <i>message</i> to the system logger prefixed with the JavaScript filename and line number. Log entries are emitted using the <b>LOG_AUTHPRIV</b> flag meaning that the log entries usually ends up in the file /var/log/secure. The <b>log()</b> method is usually only used when debugging rules. The <b>Action</b> and <b>Subject</b> types has suitable <b>toString()</b> methods defined for easy logging, for example,</p>
 <pre>polkit.addRule(function(action, subject) {
    if (action.id == &quot;org.freedesktop.policykit.exec&quot;) {
        polkit.log(&quot;action=&quot; + action);
        polkit.log(&quot;subject=&quot; + subject);
    }
});</pre> <p>will produce the following when the user runs 'pkexec -u bateman bash -i' from a shell:</p>
 <pre>May 24 14:28:50 thinkpad polkitd[32217]: /etc/polkit-1/rules.d/10-test.rules:3: action=[Action id='org.freedesktop.policykit.exec' command_line='/usr/bin/bash -i' program='/usr/bin/bash' user='bateman' user.gecos='Patrick Bateman' user.display='Patrick Bateman (bateman)']
May 24 14:28:50 thinkpad polkitd[32217]: /etc/polkit-1/rules.d/10-test.rules:4: subject=[Subject pid=1352 user='davidz' groups=davidz,wheel, seat='seat0' session='1' local=true active=true]</pre> <h3>The Action type</h3>
<p>The <i>action</i> parameter passed to user functions is an object with information about the action being checked. It is of type <b>Action</b> and has the following attribute:</p>
<p><b>string</b> id</p>
<p>The action identifier, for example <i>org.freedesktop.policykit.exec</i>.</p>
<p>The following methods are available on the <b>Action</b> type:</p>
<p><b>string lookup(string </b><i>key</i><b>);</b></p>
<p>The <b>lookup()</b> method is used to lookup the polkit variables passed from the mechanism. For example, the <b><a href="/docs/linux/man/1-pkexec/">pkexec</a></b>(1) mechanism sets the variable <i>program</i> which can be obtained in JavaScript using the expression action.lookup(&quot;program&quot;). If there is no value for the given <i>key</i>, then <b>undefined</b> is returned.</p>
<p>Consult the documentation for each mechanism for what variables are available for each action.</p> <h3>The Subject type</h3>
<p>The <i>subject</i> parameter passed to user functions is an object with information about the process being checked. It is of type <b>Subject</b> and has the following attributes</p>
<p><b>int</b> pid</p>
<p>The process id.</p>
<p><b>int</b> uid</p>
<p>The UID of the user of the subject.</p>
<p><b>string</b> user</p>
<p>The user name.</p>
<p><b>string[]</b> groups</p>
<p>Array of groups that <i>user</i> user belongs to.</p>
<p><b>string</b> seat</p>
<p>The seat that the subject is associated with - blank if not on a local seat.</p>
<p><b>string</b> session</p>
<p>The session that the subject is associated with.</p>
<p><b>string</b> system_unit</p>
<p>The systemd unit that the subject's process is part of (if any). Note that this can only match on system units, as user units can be created with any name without privileges (unlike system units which require root to create). A process running in a user unit will return the user session unit in this attribute (e.g.: user-1000.service).</p>
<p><b>boolean</b> local</p>
<p>Set to <b>true</b> only if seat is local.</p>
<p><b>boolean</b> no_new_privileges</p>
<p>Set only if <i>system_unit</i> is not empty, and set to <b>true</b> only if the referenced systemd service unit has the <i>NoNewPrivileges=</i> setting enabled. This ensures that the process cannot gain any new privileges via executing setuid binaries.</p>
<p><b>boolean</b> active</p>
<p>Set to <b>true</b> only if the session is active.</p>
<p>The following methods are available on the <b>Subject</b> type:</p>
<p><b>boolean isInGroup(string </b><i>groupName</i><b>);</b></p>
<p><b>boolean isInNetGroup(string </b><i>netGroupName</i><b>);</b></p>
<p>The <b>isInGroup()</b> method can be used to check if the subject is in a given group and <b>isInNetGroup()</b> can be used to check if the subject is in a given netgroup.</p> <h3>Authorization Rules Examples</h3>
<p>Allow all users in the admin group to perform user administration without changing policy for other users:</p>
 <pre>polkit.addRule(function(action, subject) {
    if (action.id == &quot;org.freedesktop.accounts.user-administration&quot; &amp;&amp;
        subject.isInGroup(&quot;admin&quot;)) {
        return polkit.Result.YES;
    }
});</pre> <p>Define administrative users to be the users in the wheel group:</p>
 <pre>polkit.addAdminRule(function(action, subject) {
    return [&quot;unix-group:wheel&quot;];
});</pre> <p>Forbid users in group children to change hostname configuration (that is, any action with an identifier starting with org.freedesktop.hostname1.) and allow anyone else to do it after authenticating as themselves:</p>
 <pre>polkit.addRule(function(action, subject) {
    if (action.id.indexOf(&quot;org.freedesktop.hostname1.&quot;) == 0) {
        if (subject.isInGroup(&quot;children&quot;)) {
            return polkit.Result.NO;
        } else {
            return polkit.Result.AUTH_SELF_KEEP;
        }
    }
});</pre> <p>Run an external helper to determine if the current user may reboot the system:</p>
 <pre>polkit.addRule(function(action, subject) {
    if (action.id.indexOf(&quot;org.freedesktop.login1.reboot&quot;) == 0) {
        try {
            // user-may-reboot exits with success (exit code 0)
            // only if the passed username is authorized
            polkit.spawn([&quot;/opt/company/bin/user-may-reboot&quot;,
                          subject.user]);
            return polkit.Result.YES;
        } catch (error) {
            // Nope, but do allow admin authentication
            return polkit.Result.AUTH_ADMIN;
        }
    }
});</pre> <p>The following example shows how the authorization decision can depend on variables passed by the <b><a href="/docs/linux/man/1-pkexec/">pkexec</a></b>(1) mechanism:</p>
 <pre>polkit.addRule(function(action, subject) {
    if (action.id == &quot;org.freedesktop.policykit.exec&quot; &amp;&amp;
        action.lookup(&quot;program&quot;) == &quot;/usr/bin/cat&quot;) {
        return polkit.Result.AUTH_ADMIN;
    }
});</pre> <p>The following example shows another use of variables passed from the mechanism. In this case, the mechanism is <b>UDisks</b>[10] which defines a set of <b>actions and variables</b>[11] that is used to match on:</p>
 <pre>// Allow users in group 'engineers' to perform any operation on
// some drives without having to authenticate
//
polkit.addRule(function(action, subject) {
    if (action.id.indexOf(&quot;org.freedesktop.udisks2.&quot;) == 0 &amp;&amp;
        action.lookup(&quot;drive.vendor&quot;) == &quot;SEAGATE&quot; &amp;&amp;
        action.lookup(&quot;drive.model&quot;) == &quot;ST3300657SS&quot; &amp;&amp;
        subject.isInGroup(&quot;engineers&quot;)) {
            return polkit.Result.YES;
        }
    }
});</pre> <p>Allow all processes running as part of the admin.service systemd system unit to perform user administration, as long as they cannot gain new privileges:</p>
 <pre>polkit.addRule(function(action, subject) {
    if (action.id == &quot;org.freedesktop.accounts.user-administration&quot; &amp;&amp;
        subject.system_unit == &quot;admin.service&quot; &amp;&amp;
        subject.no_new_privileges) {
        return polkit.Result.YES;
    }
});</pre> <h2>AUTHOR</h2>
<p>Written by David Zeuthen &lt;davidz@redhat.com&gt; with a lot of help from many others.</p> <h2>BUGS</h2>
<p>Please send bug reports to either the distribution or the polkit-devel mailing list, see <b>https://github.com/polkit-org/polkit#bugs-and-development</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-polkitd/">polkitd</a></b>(8), <b><a href="/docs/linux/man/1-pkaction/">pkaction</a></b>(1), <b><a href="/docs/linux/man/1-pkcheck/">pkcheck</a></b>(1), <b><a href="/docs/linux/man/1-pkexec/">pkexec</a></b>(1), <b><a href="/docs/linux/man/1-pkttyagent/">pkttyagent</a></b>(1)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>/usr/share/gtk-doc/html/polkit-1/polkit-architecture.png</dd> 
<dt> 2.</dt> 
<dd>GObjectIntrospection</dd>
</dl>
<p>https://live.gnome.org/GObjectIntrospection</p>
<dl> 
<dt> 3.</dt> 
<dd>developer documentation</dd>
</dl>
<p>http://www.freedesktop.org/software/polkit/docs/latest/</p>
<dl> 
<dt> 4.</dt> 
<dd>/usr/share/gtk-doc/html/polkit-1/polkit-authentication-agent-example.png</dd> 
<dt> 5.</dt> 
<dd>/usr/share/gtk-doc/html/polkit-1/polkit-authentication-agent-example-wheel.png</dd> 
<dt> 6.</dt> 
<dd>Freedesktop.org Icon Naming Specification</dd>
</dl>
<p>http://standards.freedesktop.org/icon-naming-spec/icon-naming-spec-latest.html</p>
<dl> 
<dt> 7.</dt> 
<dd>JavaScript</dd>
</dl>
<p>http://en.wikipedia.org/wiki/JavaScript</p>
<dl> 
<dt> 8.</dt> 
<dd>ECMA-262 edition 5</dd>
</dl>
<p>http://en.wikipedia.org/wiki/ECMAScript#ECMAScript.2C_5th_Edition</p>
<dl> 
<dt> 9.</dt> 
<dd><b>Date</b></dd>
</dl>
<p>https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date</p>
<dl> 
<dt>10.</dt> 
<dd>UDisks</dd>
</dl>
<p>http://udisks.freedesktop.org/docs/latest/udisks.8.html</p>
<dl> 
<dt>11.</dt> 
<dd>actions and variables</dd>
</dl>
<p>http://udisks.freedesktop.org/docs/latest/udisks-polkit-actions.html</p>
