---

title: "ipa-pwpolicy(1)"
name: "ipa-pwpolicy"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ipa-pwpolicy/"
description: "ipa-pwpolicy – Display or modify the IPA password policy"
---

<p> ipa-pwpolicy &#8211; Display or modify the IPA password policy </p>
<h2>SYNOPSIS</h2>
<p> ipa-pwpolicy [&#8211;maxlife days] [&#8211;minlife hours] [&#8211;history number] [&#8211;minclasses number] [&#8211;minlength number]</p>
<dl>
<dt>ipa-pwpolicy &#8211;show</dt>
</dl>
<h2>DESCRIPTION</h2>
<p> Displays or updates the IPA password policy. </p>
<h2>OPTIONS</h2>
<dl>
<dt><code>--maxlife</code>=<i>days</i></dt>
<dd> Set the maximum Password Lifetime in days</dd>
<dt><code>--minlife</code>=<i>hours</i></dt>
<dd> Set the minimum Password Lifetime in hours</dd>
<dt><code>--history</code>=<i>integer</i></dt>
<dd> The number of passwords stored in the password history. A value of 0 means do not store a password history.</dd>
<dt><code>--minclasses</code>=<i>integer</i></dt>
<dd> Set the minimum number of character classes required in a password. The classes are alpha, numeric, mixed-case and special characters.</dd>
<dt><code>--minlength</code>=<i>integer</i></dt>
<dd> Set the minimum password length.</dd>
<dt><code>--show</code></dt>
<dd> Display the current password policy.</dd>
<dt><code>-v</code>, <code>--verbose</code></dt>
<dd> Display the XML-RPC request and response for more verbose debugging output</dd></dl>
<h2>EXIT STATUS</h2>
<p> The exit status is 0 on success, nonzero on error. </p>
