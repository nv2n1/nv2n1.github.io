---
title: "pwaccessd.conf(5)"
name: "pwaccessd-conf"
section: "5"
letter: "p"
url: "/docs/linux/man/5-pwaccessd-conf/"
description: "pwaccessd.conf – configuration file for pwaccessd"
---

<p>pwaccessd.conf – configuration file for pwaccessd</p> <h2>SYNOPSIS</h2>
<p>/etc/account-utils/pwaccessd.conf</p><p>/etc/account-utils/pwaccessd.conf.d/*.conf</p><p>/usr/share/account-utils/pwaccessd.conf</p><p>/usr/share/account-utils/pwaccessd.conf.d/*.conf</p><h2>DESCRIPTION</h2>
<p>pwaccessd.conf configures <b>pwaccessd</b>(8), the service which provides passwd and shadow information and which verifies passwords and checks account expiration.</p> <h2>CONFIGURATION DIRECTORIES AND PRECEDENCE</h2>
<p>The configuration is read following the <b>UAPI Configuration Files Specification</b>[1]. The main configuration file pwaccessd.conf is looked up in the account-utils namespace below the following directories, listed here from lowest to highest precedence:</p>
<p>/usr/share/account-utils/</p>
<p>Vendor defaults shipped by the distribution package. Files here should not be edited by the administrator, as they may be overwritten on package updates.</p>
<p>/etc/account-utils/</p>
<p>Local administrator configuration. Settings here take precedence over the vendor defaults and are the recommended place for local changes.</p>
<p>In addition to the main configuration file, drop-in files with a .conf suffix are read from a pwaccessd.conf.d/ directory located next to the main file in each of the directories above (for example /etc/account-utils/pwaccessd.conf.d/ and /usr/share/account-utils/pwaccessd.conf.d/).</p>
<p>All files are merged into a single configuration.</p> <h2>FILE FORMAT</h2>
<p>The file uses a simple INI-style syntax. It is organized into sections (groups) and <i>key</i>=<i>value</i> assignments. Everything following a # character is treated as a comment and ignored. Leading and trailing whitespace around values are stripped.</p>
<p>For each setting <b>pwaccessd</b> first looks in the section that matches the affected operation. If the key is not present there, it falls back to the [global] section. This allows one to set a default in [global] and override it per operation.</p> <h2>SECTIONS</h2>
<p>The following sections are recognized. The per-operation sections correspond to the Varlink methods of the same name provided by <b>pwaccessd</b>(8).</p>
<p>[global]</p>
<p>Default values used as a fallback for all operations when a key is not set in the operation specific section.</p>
<p>[ExpiredCheck]</p>
<p>Applies to requests which check whether the password or account of a user has expired.</p>
<p>[GetUserRecord]</p>
<p>Applies to requests which return the passwd and shadow record of an account.</p>
<p>[VerifyPassword]</p>
<p>Applies to requests which verify the password of an account.</p> <h2>VARIABLES</h2>
<p><i>allow</i></p>
<p>A comma-separated list of users who are granted access to the operation of the enclosing section beyond their own account, in addition to root. Each entry is either a user name or a numeric UID. Whitespace around the entries is ignored.</p><p>Account names which cannot be resolved to a valid UID are skipped. The UID 0 (root) is always allowed and is therefore ignored if listed explicitly.</p>
<p>This key is honored in the [GetUserRecord], [VerifyPassword] and [ExpiredCheck] sections. If it is not set in the relevant section, the value from the [global] section is used. If it is set in neither, only the account owner and root have access.</p> <p><i>SpMin</i></p>
<p>A boolean value which controls whether the minimum password age (the <i>sp_min</i> field of the <b><a href="/docs/linux/man/5-shadow/">shadow</a></b>(5) entry) is taken into account during the expiration check. When enabled, a password that is younger than <i>sp_min</i> days is reported as not yet changeable.</p><p>This key is read from the [ExpiredCheck] section and, if not set there, from the [global] section. If it is set in neither, the built-in default <b>false</b> is used.</p> <h2>EXAMPLE</h2>
<p><b>Example 1. /etc/account-utils/pwaccessd.conf</b></p>
 <pre>[global]
# For mariadb:user mysql/mariadb needs to authenticate as database
# user so that the database user can get access to the database.
allow = mysql
[VerifyPassword]
# Only 'auth-service', the user with the UID 471 and may verify
# passwords, this overrides the value from [global] for this
# operation
allow = auth-service, 471
[ExpiredCheck]
# Use the minimum password age for the expiration check
SpMin = true
      </pre> <h2>SEE ALSO</h2>
<p><b>pwaccessd</b>(8), <b>pam_unix_ng</b>(8), <b><a href="/docs/linux/man/5-passwd/">passwd</a></b>(5), <b><a href="/docs/linux/man/5-shadow/">shadow</a></b>(5)</p>
<p><b>UAPI Configuration Files Specification</b>[1]</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>UAPI Configuration Files Specification</dd>
</dl>
<p>https://uapi-group.org/specifications/specs/configuration_files_specification/</p>
