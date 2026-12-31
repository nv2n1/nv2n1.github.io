---

title: "lchage(1)"
name: "lchage"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lchage/"
description: "lchage – Display or change user password policy"
---

<p>lchage – Display or change user password policy</p>
 <h2>SYNOPSIS</h2>
<pre><code>lchage [OPTION]... user</code></pre><h2>DESCRIPTION</h2>
<p>Displays or allows changing password policy of <i>user</i>.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b>, <b>--date</b>=<i>days</i></dt> 
<dd>Set the date of last password change to <i>days</i> after Jan 1 1970. <p>Set <i>days</i> to -1 to disable password expiration (i.e. to ignore <b>--mindays</b>, and <b>--maxdays</b> and related settings).</p> <p>Set <i>days</i> to 0 to enforce password change on next login. (This also disables password expiration until the password is changed.)</p>  </dd> 
<dt><b>-E</b>, <b>--expire</b>=<i>days</i></dt> 
<dd>Set the account expiration date to <i>days</i> after Jan 1 1970. Set <i>days</i> to -1 to disable account expiration.  </dd> 
<dt><b>-i</b>, <b>--interactive</b></dt> 
<dd>Ask all questions when connecting to the user database, even if default answers are set up in <b>libuser</b> configuration.  </dd> 
<dt><b>-I</b>, <b>--inactive</b>=<i>days</i></dt> 
<dd>Disable the account after <i>days</i> after password expires (after the user is required to change the password). Set <i>days</i> to -1 to keep the account enabled indefinitely after password expiration.  </dd> 
<dt><b>-l</b>, <b>--list</b></dt> 
<dd>Only list current <i>user</i>'s policy and make no changes.  </dd> 
<dt><b>-m</b>, <b>--mindays</b>=<i>days</i></dt> 
<dd>Require at least <i>days</i> days between password changes. Set <i>days</i> to 0 or -1 to disable this requirement. <p>If this value is larger than the value set by <b>--maxdays</b>, the user cannot change the password.</p>  </dd> 
<dt><b>-M</b>, <b>--maxdays</b>=<i>days</i></dt> 
<dd>Require changing the password after <i>days</i> since last password change. Set <i>days</i> to -1 to disable password expiration.  </dd> 
<dt><b>-W</b>, <b>--warndays</b>=<i>days</i></dt> 
<dd>Start warning the user <i>days</i> before password expires (before the user is required to change the password). Set <i>days</i> to 0 or -1 to disable the warning.  </dd>
</dl> <h2>EXIT STATUS</h2>
<p>The exit status is 0 on success, nonzero on error.</p>
 <h2>NOTES</h2>
<p>Note that “account expiration” (set by <b>--expire</b>) is distinct from “password expiration” (set by <b>--maxdays</b>). Account expiration happens on a fixed date regardless of password changes. Password expiration is relative to the date of last password change.</p>
