---
title: "Devel::DictionariesCommon(3)"
name: "devel-dictionariescommon"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-dictionariescommon/"
description: "Devel::DictionariesCommon.pm – dictionaries-common library for its debhelper-like scripts"
---

<p>Devel::DictionariesCommon.pm – dictionaries-common library for its debhelper-like scripts</p> <h2>SYNOPSIS</h2>
<pre><code>    use Devel::DictionariesCommon q(:all)</code></pre><h2>DESCRIPTION</h2>
<p>Common functions for use from the dictionaries-common debhelper-like installdeb-* scripts.</p> <h2>CALLING FUNCTIONS</h2>
<dl> 
<dt>&quot;dico_warning&quot;</dt> 
<dd>Wrapper to debhelper warning function  <pre>  dico_warning(&quot;warning message&quot;)
    </pre> </dd> 
<dt>&quot;dico_error&quot;</dt> 
<dd>Wrapper to debhelper error function  <pre>  dico_error(&quot;error message&quot;)
    </pre> </dd> 
<dt>&quot;dico_create_debconf_files&quot;</dt> 
<dd>Create .config and .template debconf files  <pre>  dico_create_debconf_files($class,$package,$dicts)
    </pre> </dd> 
<dt>&quot;dico_install_autocompat&quot;</dt> 
<dd>Install debhelper snippets for auto-compat  <pre>  dico_install_autocompat($autocompat_info,$options)
    </pre> <p>Needs:</p>  <pre>  $options-&gt;{'class'}
  $options-&gt;{'package'}
    </pre> </dd> 
<dt>&quot;dico_installcleandebconf&quot;</dt> 
<dd>Call dh_installdebconf and do the clean up  <pre>  dico_installcleandebconf($class)
    </pre> </dd> 
<dt>&quot;dico_populate_substvars&quot;</dt> 
<dd>Populate $class:Depends substvars  <pre> dico_populate_substvars($options)
    </pre> <p>Needs:</p>  <pre>  $options-&gt;{'class'}
  $options-&gt;{'package'}
    </pre> </dd> 
<dt>&quot;dico_process_aspell_simple&quot;</dt> 
<dd>Postprocess aspell official dictionary after installation and return info found  <pre>  \%autocompat = dico_process_aspell_simple($options)
    </pre> <p>Needs:</p>  <pre>  $options-&gt;{'program'}
  $options-&gt;{'lib_dir'}
  $options-&gt;{'usr_lib_dir'}
  $options-&gt;{'usr_share_dir'}
    </pre> <p>Should only be used if $dh{ASPELL_SIMPLE} is enabled, after make install from aspell dict has been run. This will get $lang info from Makefile.pre. Other info will be extracted from installed .rws and .dat. Will install .cwl files after it and try guessing correct values for auto-compat and auto-hash</p> </dd> 
<dt>&quot;dico_process_autocompat&quot;</dt> 
<dd>Parse and return autocompat info from info file  <pre>  \%autocompat = dico_process_autocompat($dicts,$options)
    </pre> <p>Needs:</p>  <pre>  $options-&gt;{'class'}
    </pre> </dd> 
<dt>&quot;dico_process_infofile&quot;</dt> 
<dd>Parse, install and return info about info file  <pre>  \%infofile = dico_process_infofile($options)
    </pre> <p>Needs:</p>  <pre>  $options-&gt;{'class'}
  $options-&gt;{'package'}
  $options-&gt;{'lib_dir'}
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Debian dictionaries-common policy.</p> <h2>AUTHORS</h2>
<pre> Rafael Laboissiere
 Agustin Martin
</pre>
