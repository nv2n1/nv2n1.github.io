---

title: "mc-tool(1)"
name: "mc-tool"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mc-tool/"
description: "mc-tool – manipulate Mission Control accounts from the command line"
---

<p>mc-tool – manipulate Mission Control accounts from the command line</p> <h2>SYNOPSIS</h2>
<p>mc-tool list</p><p>mc-tool add PROFILE DISPLAY-NAME [PARAMETER-SETTINGS...]</p><p>mc-tool add MANAGER/PROTOCOL [PARAMETER-SETTINGS...]</p><p>mc-tool update ACCOUNT [PARAMETER-SETTINGS...]</p><p>mc-tool display ACCOUNT DISPLAY-NAME</p><p>mc-tool nick ACCOUNT NICKNAME</p><p>mc-tool service ACCOUNT SERVICE-NAME</p><p>mc-tool icon ACCOUNT ICON</p><p>mc-tool show ACCOUNT</p><p>mc-tool get ACCOUNT PARAMETER [PARAMETER...]</p><p>mc-tool auto-presence ACCOUNT STATUS [MESSAGE]</p><p>mc-tool request ACCOUNT STATUS [MESSAGE]</p><p>mc-tool auto-connect ACCOUNT on|off</p><p>mc-tool remove ACCOUNT</p><h2>DESCRIPTION</h2>
<p><b>mc-tool</b>'s usage depends on its first argument (the &quot;command&quot;)</p>
 <h3>SPECIFYING ACCOUNTS</h3>
<p>Where an account name is needed, it may be given as a full object path (e.g. <b>/org/freedesktop/Telepathy/Account/gabble/jabber/example</b>), or as the unique account-specific suffix (e.g. <b>gabble/jabber/example</b>).</p>
 <h3>SPECIFYING PARAMETER SETTINGS</h3>
<p>Many commands take arguments that represent Telepathy connection manager parameters (see the Telepathy Specification for details of these). Each argument has the following form:</p>
<p><i>TYPE</i><b>:</b><i>NAME</i><b>=</b><i>VALUE</i></p>
<p>where <i>TYPE</i> is either <b>int</b>, <b>uint</b>, <b>bool</b>, or <b>string</b> (other parameter types exist, but are currently unsupported by <b>mc-tool</b>), <i>NAME</i> is the name of the connection manager parameter (e.g. <b>account</b> or <b>password</b>), and <i>VALUE</i> is the parameter's value (with integers in decimal, and booleans as <b>0</b> or <b>1</b>).</p>
<p>The <b>update</b> command also accepts arguments of the form <b>clear:</b><i>NAME</i> which delete the named parameter from the account configuration.</p> <h3>LIST</h3>
<p><b>mc-tool list</b> lists the available accounts.</p>
 <h3>ADD</h3>
<p><b>mc-tool add</b> adds an account. The connection manager and protocol can either be given as the name of a Mission Control <i>profile</i>, (e.g. <b>gtalk</b>), or as a slash-separated connection manager name and protocol (e.g. <b>gabble/jabber</b>).</p>
 <h3>DISPLAY</h3>
<p><b>mc-tool display</b> <i>ACCOUNT DISPLAY-NAME</i> sets the <b>DisplayName</b> property of <i>ACCOUNT</i> to <i>DISPLAY-NAME.</i></p>
 <h3>NICK</h3>
<p><b>mc-tool nick</b> <i>ACCOUNT NICKNAME</i> sets the <b>Nickname</b> property of <i>ACCOUNT</i> to <i>NICKNAME</i>.</p>
 <h3>SERVICE</h3>
<p><b>mc-tool service</b> <i>ACCOUNT SERVICE-NAME</i> sets the <b>Service</b> property of <i>ACCOUNT</i> to <i>SERVICE-NAME</i>.</p>
 <h3>ICON</h3>
<p><b>mc-tool icon</b> <i>ACCOUNT ICON</i> sets the <b>Icon</b> property of <i>ACCOUNT</i> to <i>ICON</i>.</p>
 <h3>SHOW</h3>
<p><b>mc-tool show</b> <i>ACCOUNT</i> shows information about <i>ACCOUNT</i>.</p>
 <h3>GET</h3>
<p><b>mc-tool get</b> <i>ACCOUNT</i> <i>PARAMETER</i> [<i>PARAMETER</i>...] shows the values of the given parameters of <i>ACCOUNT</i>.</p>
 <h3>ENABLE</h3>
<p><b>mc-tool enable</b> <i>ACCOUNT</i> sets the <b>Enabled</b> property of <i>ACCOUNT</i> to <b>True</b>.</p>
 <h3>DISABLE</h3>
<p><b>mc-tool disable</b> <i>ACCOUNT</i> sets the <b>Enabled</b> property of <i>ACCOUNT</i> to <b>False</b>.</p>
 <h3>AUTO-PRESENCE</h3>
<p><b>mc-tool auto-presence</b> <i>ACCOUNT</i> <i>STATUS</i> [<i>MESSAGE</i>] sets the <b>AutomaticPresence</b> property of <i>ACCOUNT</i> to <i>STATUS</i> with optional message <i>MESSAGE</i>.</p>
 <h3>REQUEST</h3>
<p><b>mc-tool request</b> <i>ACCOUNT</i> <i>STATUS</i> [<i>MESSAGE</i>] sets the <b>RequestedPresence</b> property of <i>ACCOUNT</i> to <i>STATUS</i> with optional message <i>MESSAGE</i>; this is how you tell an account to connect or go offline, for example.</p>
 <h3>AUTO-CONNECT</h3>
<p><b>mc-tool auto-connect</b> <i>ACCOUNT</i> <b>on</b> sets the <b>ConnectAutomatically</b> property of <i>ACCOUNT</i> to <b>True</b>. <b>mc-tool auto-connect</b> <i>ACCOUNT</i> <b>off</b> sets it to <b>False</b>.</p>
