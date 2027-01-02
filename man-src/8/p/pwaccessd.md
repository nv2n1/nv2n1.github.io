---
title: "pwaccessd(8)"
name: "pwaccessd"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pwaccessd/"
description: "pwaccessd, pwaccessd.service, pwaccessd.socket – manage passwd and shadow information"
---

<p>pwaccessd, pwaccessd.service, pwaccessd.socket – manage passwd and shadow information</p> <h2>SYNOPSIS</h2>
<p>pwaccessd.service</p><p>pwaccessd.socket</p><p>/usr/libexec/pwaccessd [OPTIONS]</p><h2>DESCRIPTION</h2>
<p><b>pwaccessd</b> is a <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) socket-activated service which provides account information in struct passwd and struct shadow format. It is capable of checking if a password or account has expired and verifies passwords.</p>
<p>By default, normal users only have access to their own passwd and shadow entries. The root user has access to all accounts. Specific users can be granted extended access via configuration.</p> <h2>OPTIONS</h2>
<p><b>-s</b>, <b>--socket</b></p>
<p>Activation through socket. This is the standard mode when running under systemd.</p>
<p><b>-d</b>, <b>--debug</b></p>
<p>Enable debug mode.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Enable verbose logging.</p>
<p><b>-?</b>, <b>--help</b></p>
<p>Give the help list.</p>
<p><b>--version</b></p>
<p>Print program version.</p> <h2>VARLINK INTERFACES</h2>
<p>The <b>pwaccessd</b> daemon exposes the following functionality via Varlink interfaces:</p>
<p><b>GetAccountName</b></p>
<p>Provides the user name corresponding to a given UID.</p>
<p><b>GetUserRecord</b></p>
<p>Provides the passwd and shadow entry for a given UID or account name.</p>
<p><b>GetGroupRecord</b></p>
<p>Provides the group entry for a given GID or group name.</p>
<p><b>VerifyPassword</b></p>
<p>Validates a password for a specific user.</p>
<p><b>ExpiredCheck</b></p>
<p>Checks if a user account or password is expired.</p> <h2>CONFIGURATION</h2>
<p><b>pwaccessd</b> reads its configuration from pwaccessd.conf. It follows the UAPI Configuration Files Specification, meaning it searches for configuration files in directories such as /usr/share/account-utils/, /run/account-utils/, and /etc/account-utils/. Files in /etc/account-utils/ take precedence.</p>
<p>The configuration format is INI-style. The primary configuration key is <i>allow</i>. This key accepts a list of user accounts that are allowed to read all passwd and shadow entries, in addition to root.</p>
<p>The <i>allow</i> key can be defined within specific sections (groups) corresponding to the Varlink interface methods:</p>

<p>•[GetUserRecord]</p>

<p>•[VerifyPassword]</p>

<p>•[ExpiredCheck]</p>
<p>If the key is not found in the specific section, <b>pwaccessd</b> will fall back to looking in the [global] section.</p>
<p><b>Example 1. Example pwaccessd.conf</b></p>
 <pre>[global]
# Allow user 'admin' to perform all actions
allow = admin
[VerifyPassword]
# Allow 'auth-service' to verify passwords, overriding global
allow = auth-service
      </pre> <h2>FILES</h2>
<p>/usr/libexec/pwaccessd</p>
<p>The daemon binary.</p>
<p>/etc/account-utils/pwaccessd.conf</p>
<p>The main configuration file.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/1-expiry/">expiry</a></b>(1), <b><a href="/docs/linux/man/1-passwd/">passwd</a></b>(1), <b><a href="/docs/linux/man/5-passwd/">passwd</a></b>(5), <b><a href="/docs/linux/man/5-shadow/">shadow</a></b>(5), <b>pam_unix_ng</b>(8)</p>
