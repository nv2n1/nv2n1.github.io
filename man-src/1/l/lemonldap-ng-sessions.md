---
title: "lemonldap-ng-sessions(1)"
name: "lemonldap-ng-sessions"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lemonldap-ng-sessions/"
description: "lemonldap-ng-sessions – Scripting CLI for LemonLDAP::NG sessions"
---

<p>lemonldap-ng-sessions – Scripting CLI for LemonLDAP::NG sessions</p> <h2>SYNOPSIS</h2>
<pre><code>  lemonldap-ng-sessions [&lt;options&gt;] &lt;command&gt; [&lt;arguments&gt; ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>Commands</b>:</p>
<dl> 
<dt><b>&quot;get&quot;</b>: get one or several session from known IDs</dt> 
 
<dt><b>&quot;search&quot;</b>: search for sessions</dt> 
 
<dt><b>count</b>: alias for <b>search --count</b></dt> 
 
<dt><b>&quot;delete&quot;</b>: delete existing sessions</dt> 
 
<dt><b>&quot;setKey&quot;</b>: add/change key in existing session</dt> 
 
<dt><b>&quot;delKey&quot;</b>: delete key from existing session</dt> 
 
<dt><b>&quot;secondfactors&quot;</b>: manage second factors</dt> 
 
<dt><b>&quot;consents&quot;</b>: manage OIDC user consents</dt> 
 
<dt><b>&quot;backup&quot;</b>: dump all sessions</dt> 
 
<dt><b>&quot;restore&quot;</b>: restore sessions from a dump file</dt> 
 
<dt><b>&quot;history&quot;</b>: manage login history</dt> 

</dl>
<p><b>Options</b>:</p>
<dl> 
<dt><b>--help</b>: Show full help</dt> 
 
<dt><b>--select</b>: Select which fields to print</dt> 
 
<dt><b>--backend</b>: Specify session backend</dt> 
 
<dt><b>--persistent</b>: Search in persistent sessions</dt> 
 
<dt><b>--refresh-tokens</b>: Search into refresh_tokens only</dt> 
 
<dt><b>--where</b>: Set search filter (search/delete only)</dt> 
 
<dt><b>--id-only</b>: Only return IDs (search only)</dt> 
 
<dt><b>--user</b>: Change user running the script</dt> 
 
<dt><b>--group</b>: Change group running the script</dt> 
 
<dt><b>--hash</b>: When &quot;hashed session storage&quot; is in use, indicates that the given session ID is the original value (cookie value)</dt> 
 
<dt><b>--count</b> <i>(only with </i><b><i>&quot;search&quot;</i></b><i>)</i>: display the number of matching sessions instead of their content</dt> 
 
<dt><b>--out</b>: write result into given file</dt> 

</dl> <h3>COMMANDS</h3>
<p><i>get</i></p>

<pre>    lemonldap-ng-sessions get &lt;id&gt; [&lt;id&gt; ...]
</pre>
<p>This command lets you read the content of a session.</p>
<p>You must pass one or several session IDs as parameters.</p>
<p>Examples</p>

<pre>        lemonldap-ng-sessions get 9684dd2a6489bf2be2fbdd799a8028e3
        lemonldap-ng-sessions get --persistent dwho
</pre>
<p><i>search</i></p>

<pre>    lemonldap-ng-sessions search [&lt;options&gt;]
</pre>
<p>This command lets you search for sessions.</p>
<p>It can be used to find the session IDs that other commands need.</p>
<p>You can restrict the search with options. See &quot;OPTIONS&quot;</p>
<p>Examples</p>

<pre>        lemonldap-ng-sessions search
        lemonldap-ng-sessions search --backend persistent
        lemonldap-ng-sessions search --where uid=dwho
        lemonldap-ng-sessions search --where uid=dwho \
                --id-only
        lemonldap-ng-sessions search --backend persistent \
                --where _session_uid=dwho
        lemonldap-ng-sessions search --where uid=dwho \
                --select authenticationLevel
    lemonldap-ng-sessions search --where '_startTime&gt;20240410063538'
    lemonldap-ng-sessions search --where '_startTime&lt;20240410063538'
</pre>
<p>And you can just display the number of result using <b>lemonldap-ng-sessions search --count</b></p>
<p><i>delete</i></p>

<pre>    lemonldap-ng-sessions delete &lt;id&gt; [&lt;id&gt; ...]
    lemonldap-ng-sessions delete --where &lt;filter&gt;
</pre>
<p>This command lets you delete sessions.</p>
<p>You may give it one or several session IDs to remove.</p>
<p>Examples:</p>

<pre>        lemonldap-ng-sessions delete 9684dd2a6489bf2be2fbdd799a8028e3
        lemonldap-ng-sessions delete --persistent dwho
</pre>
<p>Or you can give it a search expression.</p>
<p>Examples:</p>

<pre>        lemonldap-ng-sessions delete --where uid=dwho
        lemonldap-ng-sessions delete --persistent --where _session_uid=dwho
</pre>
<p><i>setKey</i></p>

<pre>    lemonldap-ng-sessions setKey &lt;id&gt; &lt;key&gt; &lt;value&gt; [&lt;key&gt; &lt;value&gt; ...]
</pre>
<p>This command allows you to modify one or several keys from an existing session.</p>
<p>Examples:</p>

<pre>        lemonldap-ng-sessions setKey 9684dd2a6489bf2be2fbdd799a8028e3 \
                authenticationLevel 1
</pre>
<p><i>delKey</i></p>

<pre>    lemonldap-ng-sessions delKey &lt;id&gt; &lt;key&gt; [&lt;key&gt; ...]
</pre>
<p>This command lets you remove a key from an existing session.</p>
<p>You must specify a session ID, and one of several session keys to remove.</p>
<p>Examples:</p>

<pre>        lemonldap-ng-sessions delKey --persistent dwho _oidcConsents
</pre>
<p><i>secondfactors</i></p>

<pre>    lemonldap-ng-sessions secondfactors &lt;command&gt; &lt;user&gt; [&lt;id&gt; ... ]
</pre>
<p><b>Commands</b>:</p>
<dl> 
<dt><b>get</b> &lt;user&gt;</dt> 
<dd>show all second factors for a user</dd> 
<dt><b>delete</b> &lt;user&gt; &lt;id&gt; [&lt;id&gt; ...]</dt> 
<dd>delete second factors for a user. The ID must match one of the IDs returned by the &quot;show&quot; command.</dd> 
<dt><b>delType</b> [&lt;user&gt;|--all] &lt;type&gt; [&lt;type&gt; ...]</dt> 
<dd>delete all second factors of a given type for a user</dd> 
<dt><b>migrateu2f</b> [&lt;user&gt;|--all]</dt> 
<dd>migrate U2F device registrations to WebAuthn device registrations</dd>
</dl>
<p><i>consents</i></p>

<pre>    lemonldap-ng-sessions consents &lt;command&gt; &lt;user&gt; [&lt;id&gt; ... ]
</pre>
<p>Commands:</p>

<pre>    get &lt;user&gt;
        show all OIDC consents for a user
    delete &lt;user&gt; &lt;id&gt; [&lt;id&gt; ...]
        delete OIDC consents for a user
</pre>
<p><i>backup</i></p>

<pre>    lemonldap-ng-sessions backup &gt; file
    # or
    lemonldap-ng-sessions backup --out file
    # or limited to persistent sessions
    lemonldap-ng-sessions backup --persistent --out file
    # or limited to OIDC refresh_tokens
    lemonldap-ng-sessions backup --refresh-tokens --out file
</pre>
<p>Simple command to dump all sessions or only persistent or refresh_tokens.</p>
<p><i>restore</i></p>

<pre>    lemonldap-ng-sessions restore &lt; file
    # or
    lemonldap-ng-sessions restore file
</pre>
<p>Command to restore sessions using a file generated by &quot;backup&quot; command</p>
<p><i>history</i></p>

<pre>    lemonldap-ng-sessions history &lt;command&gt; &lt;user&gt;
</pre>
<p><b>Commands</b>:</p>
<dl> 
<dt><b>lastsuccessdate</b> &lt;user&gt;</dt> 
<dd>display last successful login time for a user</dd> 
<dt><b>lastfailuredate</b> &lt;user&gt;</dt> 
<dd>display last failed login time for a user, along with the error message if available</dd> 
<dt><b>get</b> &lt;user&gt;</dt> 
<dd>display full login history for a user in JSON format, including both successful and failed logins with timestamps and IP addresses</dd>
</dl>
<p>All history commands require the History plugin to be enabled.</p>
<p>Examples:</p>

<pre>        lemonldap-ng-sessions history lastsuccessdate dwho
        lemonldap-ng-sessions history lastfailuredate dwho
        lemonldap-ng-sessions history get dwho
</pre>
<p>Output example for lastsuccessdate:</p>

<pre>        Thu Mar 12 10:30:45 2026
</pre>
<p>Output example for lastfailuredate:</p>

<pre>        Thu Mar 12 09:15:22 2026 (5)
</pre> <h3>OPTIONS</h3>
<dl> 
<dt><b>--select</b>,<b>-s</b></dt> 
<dd>Lets you select which fields to output in the JSON result. <p>This option can be set multiple times</p> </dd> 
<dt><b>--where</b>,<b>-w</b></dt> 
<dd>This option lets you filter your session search according to a filter. <p>For now, only one filter can be set.</p> <p>Examples:</p>  <pre>        --search uid=dwho
        --search _sessionType=OIDC
        --search '_startTime&gt;20240410063538'
        --search '_startTime&lt;20240410063538'
    </pre> </dd> 
<dt><b>--backend</b>,<b>-b</b></dt> 
<dd>This option lets you specify which session backend to use. <p>You only need it when you configured multiple session backends in your LemonLDAP::NG installation (for Persistent, SAML, CAS or OIDC sessions)</p> <p>Examples:</p>  <pre>        --backend persistent
        --backend saml
        --backend oidc
        --backend cas
    </pre> </dd> 
<dt><b>--persistent</b>,<b>-p</b></dt> 
<dd>This option is a shortcut for specifying --backend persistent and using the UID hash as a session ID <p>Example:</p>  <pre>        lemonldap-ng-sessions --backend persistent \
                get 5efe8af397fc3577e05b483aca964f1b
    </pre> <p>is the same as</p>  <pre>        lemonldap-ng-sessions get --persistent dwho
    </pre> </dd> 
<dt><b>--id-only</b>,<b>-i</b></dt> 
<dd>This option replaces the standard JSON output format with a simpler format of one session ID per line. <p>This allows some interesting combos using xargs. For example, if you want to remove all sessions started by &quot;dwho&quot;</p>  <pre>        lemonldap-ng-sessions search --where uid=dwho --id-only | \
                xargs lemonldap-ng-sessions delete
    </pre> </dd> 
<dt><b>--user</b>,<b>-u</b></dt> 
<dd>This option forces the system user that runs the script.</dd> 
<dt><b>--group</b>,<b>-g</b></dt> 
<dd>This option forces the system group that runs the script.</dd> 
<dt><b>--hash</b>, <b>-c</b></dt> 
<dd>When the session storage is protected by hashed session storage &lt;https://lemonldap-ng.org/documentation/latest/security.html#configure-security-settings&gt;, this option indicates that the given session is the original value <i>(cookie value)</i></dd>
</dl> <h2>SEE ALSO</h2>
<p>&lt;http://lemonldap-ng.org/&gt;</p> <h2>AUTHORS</h2>
<dl> 
<dt>Maxime Besson, &lt;maxime.besson@worteks.com&gt;</dt> 

</dl> <h2>BUG REPORT</h2>
<p>Use OW2 system to report bug or ask for features: &lt;https://gitlab.ow2.org/lemonldap-ng/lemonldap-ng/issues&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<dl> 
<dt>Copyright (C) 2016 by Xavier Guimard, &lt;x.guimard@free.fr&gt;</dt> 
 
<dt>Copyright (C) 2016 by Clément Oudot, &lt;clem.oudot@gmail.com&gt;</dt> 

</dl>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
