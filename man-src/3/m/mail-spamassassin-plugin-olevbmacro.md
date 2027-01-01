---
title: "Mail::SpamAssassin::Plugin::OLEVBMacro(3)"
name: "mail-spamassassin-plugin-olevbmacro"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-plugin-olevbmacro/"
description: "Mail::SpamAssassin::Plugin::OLEVBMacro – scan Office documents for evidence of OLE Macros or other exploits"
---

<p>Mail::SpamAssassin::Plugin::OLEVBMacro – scan Office documents for evidence of OLE Macros or other exploits</p> <h2>SYNOPSIS</h2>
<pre><code>  loadplugin Mail::SpamAssassin::Plugin::OLEVBMacro
  ifplugin Mail::SpamAssassin::Plugin::OLEVBMacro
    body     OLEMACRO eval:check_olemacro()
    describe OLEMACRO Attachment has an Office Macro
    body     OLEOBJ eval:check_oleobject()
    describe OLEOBJ Attachment has an Ole Object
    body     OLERTF eval:check_olertfobject()
    describe OLERTF Attachment has an Ole Rtf Object
    body     OLEMACRO_MALICE eval:check_olemacro_malice()
    describe OLEMACRO_MALICE Potentially malicious Office Macro
    body     OLEMACRO_ENCRYPTED eval:check_olemacro_encrypted()
    describe OLEMACRO_ENCRYPTED Has an Office doc that is encrypted
    body     OLEMACRO_RENAME eval:check_olemacro_renamed()
    describe OLEMACRO_RENAME Has an Office doc that has been renamed
    body     OLEMACRO_ZIP_PW eval:check_olemacro_zip_password()
    describe OLEMACRO_ZIP_PW Has an Office doc that is password protected in a zip
    body     OLEMACRO_CSV eval:check_olemacro_csv()
    describe OLEMACRO_CSV Malicious csv file that tries to exec cmd.exe detected
    body     OLEMACRO_DOWNLOAD_EXE eval:check_olemacro_download_exe()
    describe OLEMACRO_DOWNLOAD_EXE Malicious code inside the Office doc that tries to download a .exe file detected
    body     OLEMACRO_URI_TARGET eval:check_olemacro_redirect_uri()
    describe OLEMACRO_URI_TARGET Uri inside an Office doc
    body     OLEMACRO_MHTML_TARGET eval:check_olemacro_mhtml_uri()
    describe OLEMACRO_MHTML_TARGET Exploitable mhtml uri inside an Office doc
  endif</code></pre><h2>DESCRIPTION</h2>
<p>This plugin detects OLE Macros or other exploits inside Office documents attached to emails. It can detect documents inside zip files as well as encrypted documents.</p> <h2>REQUIREMENT</h2>
<p>This plugin requires Archive::Zip and IO::String perl modules.</p> <h2>USER PREFERENCES</h2>
<p>The following options can be used in both site-wide (&quot;local.cf&quot;) and user-specific (&quot;user_prefs&quot;) configuration files to customize how the module handles attached documents</p>
<dl> 
<dt>olemacro_num_mime (default: 5)</dt> 
<dd>Configure the maximum number of matching MIME parts (attachments) the plugin will scan.</dd> 
<dt>olemacro_num_zip (default: 8)</dt> 
<dd>Configure the maximum number of matching files inside the zip to scan. To disable zip scanning, set 0.</dd> 
<dt>olemacro_zip_depth (default: 2)</dt> 
<dd>Depth to recurse within zip files.</dd> 
<dt>olemacro_extended_scan ( 0 | 1 ) (default: 0)</dt> 
<dd>Scan all files for potential office files and/or macros, the &quot;olemacro_skip_exts&quot; parameter will still be honored. This parameter is off by default, this option is needed only to run &quot;eval:check_olemacro_renamed&quot; rule. If this is turned on consider adjusting values for &quot;olemacro_num_mime&quot; and &quot;olemacro_num_zip&quot; and prepare for more CPU overhead.</dd> 
<dt>olemacro_prefer_contentdisposition ( 0 | 1 ) (default: 1)</dt> 
<dd>DEPRECATED: This option is deprecated and will be removed in a future release.</dd> 
<dt>olemacro_max_file (default: 1024000)</dt> 
<dd>Limit the amount of bytes that the plugin will decode and scan from the MIME objects (attachments).</dd> 
<dt>olemacro_exts (default: (?:doc|docx|dot|pot|ppa|pps|ppt|rtf|sldm|xl|xla|xls|xlsx|xlt|xltx|xslb)$)</dt> 
<dd>Set the case-insensitive regexp used to configure the extensions the plugin targets for macro scanning.</dd> 
<dt>olemacro_macro_exts (default: (?:docm|dotm|ppam|potm|ppst|ppsm|pptm|sldm|xlm|xlam|xlsb|xlsm|xltm|xps)$)</dt> 
<dd>Set the case-insensitive regexp used to configure the extensions the plugin treats as containing a macro.</dd> 
<dt>olemacro_skip_exts (default: (?:dotx|potx|ppsx|pptx|sldx)$)</dt> 
<dd>Set the case-insensitive regexp used to configure extensions for the plugin to skip entirely, these should only be guaranteed macro free files.</dd> 
<dt>olemacro_skip_ctypes (default: ^(?:text\/))</dt> 
<dd>Set the case-insensitive regexp used to configure content types for the plugin to skip entirely, these should only be guaranteed macro free.</dd> 
<dt>olemacro_zips (default: (?:zip)$)</dt> 
<dd>Set the case-insensitive regexp used to configure extensions for the plugin to target as zip files, files listed in configs above are also tested for zip.</dd> 
<dt>olemacro_download_marker (default: (?:cmd(?:\.exe)? \/c ms\^h\^ta ht\^tps?:\/\^\/))</dt> 
<dd>Set the case-insensitive regexp used to match the script used to download files from the Office document.</dd>
</dl>
