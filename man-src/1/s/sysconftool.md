---
title: "sysconftool(1)"
name: "sysconftool"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sysconftool/"
description: "sysconftool, sysconftoolize – install configuration files"
---

<p>sysconftool, sysconftoolize – install configuration files</p> <h2>SYNOPSIS</h2>
<p>sysconftool [options] [filename.dist...]</p><p>sysconftoolize</p><h2>DESCRIPTION</h2>
<p><b>sysconftool</b> is a development utility that helps to install application configuration files. <b>sysconftool</b> allows an existing application to be upgraded without losing the older version's configuration settings.</p>
<p>A new version of an application often introduces new configuration settings. Sometimes obsolete configuration settings are removed. Existing configuration settings may also now have additional options, or certain options are no longer valid any more. Because of this, an application upgrade usually installs a fresh set of configuration files, containing a default configuration that's known to work. Keeping the existing files carries the risk of the application failing to function properly due to a configuration that is no longer valid.</p>
<p>A typical application installation script copies over configuration files with default settings. Existing configuration files are backed up or overwritten. With <b>sysconftool</b>, an application will install a configuration file names filename.dist, instead of filename. Then, the application's installation script runs <b>sysconftool</b>. <b>sysconftool</b> copies filename.dist to filename, but also checks if filename from an older version of the application already exist. If filename an older <b>sysconftool</b>-installed configuration file, its configuration settings replace the defaults in filename.dist, which is then subsequently installed as filename. <b>sysconftool</b> is smart enough to:</p>

<p>•Remove configuration settings that no longer exist.</p>

<p>•Add new configuration settings.</p>

<p>•Do not preserve an older configuration setting if there's a possibility that it is no longer valid in the new version of the application.</p>
<p><b>sysconftool</b> produces a short report when it runs. The report lists every configuration setting in $filename.dist, and its disposition. The possible dispositions are:</p>
<p>new</p>
<p>This a new configuration setting that wasn't found in the existing $filename.</p>
<p>unchanged</p>
<p>This setting's value was taken from the existing $filename, replacing the default value provided by $filename.dist.</p>
<p>UPDATED</p>
<p>This setting has been previously set in $filename, but the setting's value may no longer be valid in the new version of the application, so its default value is taken from $filename.dist, and it may need to be manually adjusted.</p>
<p>All this logic is based on some additional metadata that must be included in each configuration file, that <b>sysconftool</b> reads. For this to work, both the old and the new version of the application must be <b>sysconftool</b>-ized. <b>sysconftool</b> operates in a fail-safe mode. If the old version did not use <b>sysconftool</b>, $filename is backed up to $filename.bak, and $filename is copied to $filename. This is what would essentially happen anyway without <b>sysconftool</b>. The local configuration needs to be reentered into $filename, so nothing is lost. However, the next upgrade will see <b>sysconftool</b> do its job.</p> <h2>ADDING SYSCONFTOOL SUPPORT TO AN EXISTING APPLICATION</h2>
<p><b>sysconftool</b> requires the application to use <b>autoconf</b> and <b>automake</b>. The first step is to run the <b>sysconftoolize</b> script from the application's source directory. <b>sysconftoolize</b> creates a symbolic link to the <b>sysconftool</b> script from the current directory, and appends a default install-configure rule to Makefile.am. <b>sysconftoolize</b> with the <b>--copy</b> option copies the script, instead of creating a symbolic link.</p>
<p>After running <b>sysconftoolize</b> the macro AC_PROG_SYSCONFTOOL must be manually added to configure.ac, and Makefile.am must be modified as follows.</p>
<p>Makefile.am must be modified to install configuration files as filename.dist instead of filename. The default install-configure rule assumes that sysconf_DATA lists all configuration files in sysconfdir, and runs <b>sysconftool</b> on them. This will usually have to be modified, according to the application's individual needs. Finally, Makefile.am must be modified to distribute the <b>sysconftool</b> script in the application's source distribution. Adding <b>sysconftool</b> to EXTRA_DIST is what's needed in most cases.</p>
<p>Finally, certain <b>sysconftool</b> magic incantations must be added to the application's configuration files, see <b></b><b>sysconftool</b>(7)[1] for more information. The last step involves updating the application's INSTALL instructions, so that the application can be properly installed. The following instructions must be added to INSTALL:</p>

<p>1.Run &quot;make install-configure&quot; after &quot;make install&quot;.</p>

<p>2.If this is the first <b>sysconftool</b>-ized version, DO NOT simply copy over the old configuration files, and overwrite the new configuration files. Instead, manually edit each configuration file, and manually reset each configuration setting. This is because the new configuration files include the magic code for <b>sysconftool</b>, which would be lost when the configuration file is overwritten.</p>

<p>3.If this is not the first <b>sysconftool</b>-ized version, the output of <b>make install-configure</b> must be reviewed in order to manually adjust or tweak what <b>sysconftool</b> did. Many large configuration files can result in lots of output, so the output of <b>make install-configure</b> should be saved into a file, and reviewed.</p> <h2>SEE ALSO</h2>
<p><b></b><b>sysconftoolcheck</b>(1)[2], <b></b><b>sysconftool</b>(7)[1].</p> <h2>AUTHORS</h2>
<p><b>S. Varshavchik.</b></p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd><b>sysconftool</b>(7)</dd>
</dl>
<p>https://www.courier-mta.org/sysconftool/sysconftool.7.html</p>
<dl> 
<dt> 2.</dt> 
<dd><b>sysconftoolcheck</b>(1)</dd>
</dl>
<p>https://www.courier-mta.org/sysconftool/sysconftoolcheck.1.html</p>
