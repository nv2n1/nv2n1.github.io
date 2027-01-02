---
title: "krb5-strength(5)"
name: "krb5-strength"
section: "5"
letter: "k"
url: "/docs/linux/man/5-krb5-strength/"
description: "krb5-strength – Kerberos password strength checking plugin"
---

<p>krb5-strength – Kerberos password strength checking plugin</p> <h2>SYNOPSIS</h2>
<p>MIT Kerberos:</p><pre><code>    [plugins]
      pwqual = {
        module = strength:/usr/lib/aarch64-linux-gnu/krb5/plugins/pwqual/strength.so
      }</code></pre><p>Heimdal:</p><pre><code>    [password_quality]
        policies         = krb5-strength
        policy_libraries = /usr/lib/aarch64-linux-gnu/krb5/plugins/pwqual/strength.so</code></pre><h2>DESCRIPTION</h2>
<p><i>strength.so</i> is a KDC plugin for Kerberos password strength checking for either MIT Kerberos or Heimdal provided as part of the krb5-strength package. For MIT Kerberos KDCs (or, more to the point, kadmind servers), this plugin is the recommended way of enabling strength checking. For Heimdal KDCs, you normally should use the <b>heimdal-strength</b> external program instead, but the plugin is a supported option if you want to avoid external programs for some reason.</p>
<p>For this module to be effective for either Heimdal or MIT Kerberos, you will also need to construct a dictionary. What type of dictionary you create depends on what backends you want to use: CrackLib, CDB, or SQLite.</p>
<p>For CrackLib, on Debian systems, you can install the cracklib-runtime package and use the <b>cracklib-format</b> and <b>cracklib-packer</b> utilities that come with it. The former takes a set of wordlists and outputs a wordlist in the format required by <b>cracklib-packer</b>, and the latter turns this into a CrackLib dictionary. Alternately, you can use the <b>mkdict</b> and <b>packer</b> utilities, which are included in the krb5-strength package but not installed by default. You can run them out of the <i>cracklib</i> directory of the source tree after building. (<b>mkdict</b> is the equivalent of <b>cracklib-format</b>.)</p>
<p>For building a CDB or SQLite dictionary, use <b>krb5-strength-wordlist</b>.</p> <h2>CONFIGURATION</h2>
<p>First, build and install either a CrackLib dictionary as described above. The CrackLib dictionary will consist of three files, one each ending in &quot;*.hwm&quot;, &quot;*.pwd&quot;, and &quot;*.pwi&quot;. The CDB and SQLite dictionaries will be single files, conventionally ending in &quot;*.cdb&quot; and &quot;*.sqlite&quot; respectively. Install those files somewhere on your system. Then, follow the relevant instructions below for either &quot;Heimdal&quot; or &quot;MIT Kerberos&quot;.</p>
<p>See &quot;Other Settings&quot; below for additional <i>krb5.conf</i> setting supported by both Heimdal and MIT Kerberos.</p> <h3>Heimdal</h3>
<p>There are two options: using an external password check program, or using the plugin. I recommend the external password check program unless you encounter speed problems with that approach that cause <b>kpasswd</b> to time out. If you choose to use the external program, read the <b>heimdal-strength</b> documentation instead of this documentation.</p>
<p>If using the module, first add a stanza like the following to the &quot;[appdefaults]&quot; section of your <i>/etc/krb5.conf</i> (or wherever your <i>krb5.conf</i> file is located):</p>

<pre>    krb5-strength = {
        password_dictionary        = /path/to/cracklib/dictionary
        password_dictionary_cdb    = /path/to/cdb/dictionary.cdb
        password_dictionary_sqlite = /path/to/sqlite/dictionary.sqlite
    }
</pre>
<p>The first setting configures a CrackLib dictionary, the second a CDB dictionary, and the third a SQLite dictionary. The provided path should be the full path to the dictionary files, omitting the trailing &quot;*.hwm&quot;, &quot;*.pwd&quot;, and &quot;*.pwi&quot; extensions for the CrackLib dictionary (but including the extensions for the other types). You can use any combination of the three settings. If you use more than one, CrackLib will be checked first, then CDB, and then SQLite as appropriate.</p>
<p>When checking against a CDB database, the password, the password with the first character removed, the last character removed, the first and last characters removed, the first two characters removed, and the last two characters removed will all be checked against the dictionary.</p>
<p>When checking a SQLite database, the password will be rejected if it is within edit distance one of any word in the dictionary, meaning that the database word can be formed from the password by deleting, adding, or changing a single character.</p>
<p>Then, add a new section (or modify the existing &quot;[password_quality]&quot; section) like the following:</p>

<pre>    [password_quality]
        policies         = krb5-strength
        policy_libraries = /usr/lib/aarch64-linux-gnu/krb5/plugins/pwqual/strength.so
</pre>
<p>in either <i>krb5.conf</i> or <i>kdc.conf</i>. Note that some older versions of Heimdal have a bug in the support for loading modules when &quot;policy_libraries&quot; is set. If you get an error like:</p>

<pre>    didn't find `kadm5_password_verifier' symbol in `(null)'
</pre>
<p>you may have to omit &quot;policy_libraries&quot; in your configuration and instead pass the &quot;--check-library argument&quot; to <b>kpasswdd</b> specifying the library to load.</p>
<p>If you want to also enable history checking, see <b>heimdal-history</b>(1) for further instructions.</p> <h3>MIT Kerberos</h3>
<p>To add this module to the list of password quality checks, add a section to <i>krb5.conf</i> (or to a separate <i>kdc.conf</i> if you use that) like:</p>

<pre>    [plugins]
      pwqual = {
        module = strength:/usr/lib/aarch64-linux-gnu/krb5/plugins/pwqual/strength.so
      }
</pre>
<p>to register the plugin.</p>
<p>There are two ways to tell where the dictionary is. One option is to use <i>krb5.conf</i> (and in this case you must use <i>krb5.conf</i>, even if you use a separate <i>kdc.conf</i> file). For this approach, add the following to the &quot;[appdefaults]&quot; section:</p>

<pre>    krb5-strength = {
        password_dictionary        = /path/to/cracklib/dictionary
        password_dictionary_cdb    = /path/to/cdb/dictionary.cdb
        password_dictionary_sqlite = /path/to/sqlite/dictionary.sqlite
    }
</pre>
<p>The first setting configures a CrackLib dictionary, the second a CDB dictionary, and the third a SQLite dictionary. The provided path should be the full path to the dictionary files, omitting the trailing &quot;*.hwm&quot;, &quot;*.pwd&quot;, and &quot;*.pwi&quot; extensions for the CrackLib dictionary (but including the extensions for the other types). You can use any combination of the three settings. If you use more than one, CrackLib will be checked first, then CDB, and then SQLite as appropriate.</p>
<p>When checking against a CDB database, the password, the password with the first character removed, the last character removed, the first and last characters removed, the first two characters removed, and the last two characters removed will all be checked against the dictionary.</p>
<p>When checking a SQLite database, the password will be rejected if it is within edit distance one of any word in the dictionary, meaning that the database word can be formed from the password by deleting, adding, or changing a single character.</p>
<p>The second option is to use the normal &quot;dict_path&quot; setting. In the &quot;[realms]&quot; section of your <i>krb5.conf</i> or <i>kdc.conf</i>, under the appropriate realm or realms, specify the path to the dictionary:</p>

<pre>    dict_file = /path/to/cracklib/dictionary
</pre>
<p>This will be taken as a CrackLib dictionary path, the same as the setting for password_dictionary above. The provided path should be the full path to the dictionary files, omitting the trailing &quot;*.hwm&quot;, &quot;*.pwd&quot;, or &quot;*.pwi&quot; extension. However, be aware that, if you use this approach, you will probably want to disable the built-in standard dict pwqual plugin by adding the line:</p>

<pre>    disable = dict
</pre>
<p>to the &quot;pwqual&quot; block of the &quot;[plugins]&quot; section as shown above. Otherwise, it will also try to load a dictionary at the same path to do simple dictionary matching.</p>
<p>You can also mix and match these settings, by using &quot;dict_path&quot; for the CrackLib dictionary path and <i>krb5.conf</i> for the CDB or SQLite dictionary paths. If both settings are used for the CrackLib path, <i>krb5.conf</i> overrides the &quot;dict_path&quot; setting (so that &quot;dict_path&quot; can be used for other password quality modules). There is no way to specify a CDB or SQLite dictionary via the &quot;dict_path&quot; setting.</p> <h3>Other Settings</h3>
<p>The following additional settings are supported in the &quot;[appdefaults]&quot; section of <i>krb5.conf</i> when running under either Heimdal or MIT Kerberos.</p>
<dl> 
<dt>cracklib_maxlen</dt> 
<dd>Normally, all passwords are checked with CrackLib if a CrackLib dictionary is defined. However, CrackLib's rules were designed for a world in which most passwords were four to eight characters long, and tends to spuriously reject a lot of passphrases. If this option is set to something other than its default of 0, passwords longer than that length bypass CrackLib checks. (Using a SQLite dictionary for longer passwords is strongly recommended.)</dd> 
<dt>minimum_different</dt> 
<dd>If set to a numeric value, passwords with fewer than this number of unique characters will be rejected. This can be used to reject, for example, passwords that are long strings of the same character or repetitions of small numbers of characters, which may be too easy to guess.</dd> 
<dt>minimum_length</dt> 
<dd>If set to a numeric value, passwords with fewer than that number of characters will be rejected, independent of any length restrictions in CrackLib. Note that this setting does not bypass the minimum length requirements in CrackLib itself (which, for the version embedded in this package, is eight characters).</dd> 
<dt>require_ascii_printable</dt> 
<dd>If set to a true boolean value, rejects any password that contains non-ASCII characters or ASCII control characters. Spaces are allowed; tabs are not (at least assuming the POSIX C locale). No canonicalization or character set is defined for Kerberos passwords in general, so you may want to reject non-ASCII characters to avoid interoperability problems with computers with different default character sets or Unicode normalization forms.</dd> 
<dt>require_classes</dt> 
<dd>This option allows specification of more complex character class requirements. The value of this parameter should be one or more whitespace-separated rule. Each rule has the syntax:  <pre>    [&lt;min&gt;-&lt;max&gt;:]&lt;class&gt;[,&lt;class&gt;...]
    </pre> <p>where &lt;class&gt; is one of &quot;upper&quot;, &quot;lower&quot;, &quot;digit&quot;, or &quot;symbol&quot; (without quote marks), or an integer representing a minimum number of character classes. The symbol class includes all characters other than alphanumeric characters, including space. The listed classes must appear in the password. Separate multiple required classes with a comma (and no space).</p> <p>The character class checks will be done in whatever locale the plugin or password check program is run in, which will normally be the POSIX C locale but may be different depending on local configuration.</p> <p>A simple example:</p>  <pre>    require_classes = upper,lower,digit
    </pre> <p>This requires all passwords contain at least one uppercase letter, at least one lowercase letter, and at least one digit.</p> <p>If present, &lt;min&gt; and &lt;max&gt; specify the minimum password length and maximum password length to which this rule applies. This allows one to specify character class requirements that change with password length. So, for example:</p>  <pre>    require_classes = 8-19:upper,lower 8-15:digit 8-11:symbol
    </pre> <p>requires all passwords from 8 to 11 characters long contain all four character classes, passwords from 12 to 15 characters long contain upper and lower case and a digit, and passwords from 16 to 19 characters long contain both upper and lower case. Passwords longer than 20 characters have no character class restrictions. (This example is probably used in conjunction with &quot;minimum_length = 8&quot;.)</p> <p>&quot;require_classes&quot; also supports specifying the minimum number of character classes a password should contain. For example:</p>  <pre>    require_classes = 3
    </pre> <p>would require all passwords to have a minimum of any three of the character classes.</p> <p>This can also be used with &lt;min&gt; and &lt;max&gt; ranges, as above. For example:</p>  <pre>    require_classes = 8-11:3 12-19:2
    </pre> <p>requires all passwords from 8 to 11 characters contain at least three different character classes, and passwords from 12 to 19 characters contain at least two different character classes. Ranges can overlap, as in the examples above, but this makes less sense when specifying a minimum number of classes.</p> <p>Minimum numbers of character classes can be combined with specific character classes. For example:</p>  <pre>    require_classes = symbol,3
    </pre> <p>requires all passwords contain three distinct character classes and must contain a symbol character.</p> </dd> 
<dt>require_non_letter</dt> 
<dd>If set to a true boolean value, the password must contain at least one character that is not a letter (uppercase or lowercase) or a space. This may be helpful in combination with passphrases; users may choose a stock English phrase, and this will force at least some additional complexity.</dd>
</dl>
<p>You can omit any dictionary setting and only use the above settings, in which case only the above checks and checks for passwords based on the principal will be done, bypassing any dictionary check. (But for that simple style of password strength checking, there are probably better strength checking plugins already available.)</p> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;eagle@eyrie.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2016 Russ Allbery &lt;eagle@eyrie.org&gt;</p>
<p>Copyright 2006-2007, 2009-2010, 2012-2014 The Board of Trustees of the Leland Stanford Junior University</p>
<p>Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved. This file is offered as-is, without any warranty.</p>
<p>SPDX-License-Identifier: FSFAP</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-cracklib-format/">cracklib-format</a></b>(8), <b><a href="/docs/linux/man/8-cracklib-packer/">cracklib-packer</a></b>(8), <b>heimdal-strength</b>(1), <b>krb5-strength-wordlist</b>(1)</p>
