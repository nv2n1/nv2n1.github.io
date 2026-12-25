---
title: "Debian::DictionariesCommon(3)"
name: "debian-dictionariescommon"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debian-dictionariescommon/"
description: "Debian::DictionariesCommon.pm – dictionaries-common library"
---

<p>Debian::DictionariesCommon.pm – dictionaries-common library</p> <h2>SYNOPSIS</h2>
<pre><code>    use Debian::DictionariesCommon q(:all)
    $dictionaries = parseinfo ('/var/lib/dictionaries-common/ispell/iwolof');
    loaddb ('ispell')
    updatedb ('wordlist')</code></pre><h2>DESCRIPTION</h2>
<p>Common functions for use from the dictionaries-common system.</p> <h2>CALLING FUNCTIONS</h2>
<dl> 
<dt>&quot;dico_checkroot&quot;</dt> 
<dd>Check for rootness and fail if not.</dd> 
<dt>&quot;build_emacsen_support&quot;</dt> 
<dd>Put info from dicts info files into emacsen-ispell-dicts.el</dd> 
<dt>&quot;build_jed_support&quot;</dt> 
<dd>Put info from dicts info files into jed-ispell-dicts.sl</dd> 
<dt>&quot;build_squirrelmail_support&quot;</dt> 
<dd>Build support file for squirrelmail with a list of available dictionaries and associated spellchecker calls, in php format.</dd> 
<dt>&quot;$libdir = getlibdir($class)&quot;</dt> 
<dd>Return info dir for given class.</dd> 
<dt>&quot;$default = dico_getsysdefault($class)&quot;</dt> 
<dd>Return system default value for given class.</dd> 
<dt>&quot;$libdir = getuserdefault&quot;</dt> 
<dd>Return value for user default ispell dictionary.</dd> 
<dt>&quot;dico_get_spellchecker_params($class,\%language)&quot;</dt> 
<dd>Get right params for $class (currently unused) and $language</dd> 
<dt>&quot;\%dictionaries = loaddb($class)&quot;</dt> 
<dd>Read class .db file and return a reference to a hash with its contents.</dd> 
<dt>&quot;\%result = parseinfo($file)&quot;</dt> 
<dd>Parse given info file and return a reference to a hash with the relevant data.</dd> 
<dt>setsysdefault($value)</dt> 
<dd>Set value for system default ispell dictionary.</dd> 
<dt>&quot;setuserdefault&quot;</dt> 
<dd>Set value for user default ispell dictionary, after asking to select it from the available values.</dd> 
<dt>updatedb($class)</dt> 
<dd>Parse info files for given class and update class .db file under dictionaries-common cache dir.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Debian dictionaries-common policy.</p> <h2>AUTHORS</h2>
<pre> Rafael Laboissiere
 Agustin Martin
</pre>
