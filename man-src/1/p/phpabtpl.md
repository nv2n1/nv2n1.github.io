---
title: "phpabtpl(1)"
name: "phpabtpl"
section: "1"
letter: "p"
url: "/docs/linux/man/1-phpabtpl/"
description: "phpabtpl – generate phpab templates with dependency autoloading"
---

<p>phpabtpl – generate phpab templates with dependency autoloading</p> <h2>SYNOPSIS</h2>
<pre><code>phpabtpl [OPTION...] [composer.json]</code></pre><h2>DESCRIPTION</h2>
<p><b>phpabtpl</b> is a command-line tool used to generate <b>phpab</b> autoloader templates. In addition to the regular autoloading of the package's own class files, the generated template will also include automatic loading of dependencies and statically loaded files, based on the specification read from a <i>composer.json</i> file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Print a help message and exit.</dd> 
<dt><b>--basedir</b> <i>directory</i></dt> 
<dd>Set the base directory for &quot;files&quot; autoloading. <p>This option can be used to adjust the paths for statically loaded files (Composer's &quot;files&quot; section), to treat them as relative to the specified directory rather than to the source's root. This would typical be used for packages where the actual source files are kept in a sub-directory (commonly &quot;src&quot;).</p> <p>Limitation: This directory must be somewhere above the to-be-loaded files in the file hierarchy. It will not traverse upwards.</p> </dd> 
<dt><b>--require</b> <i>composer_package</i></dt> 
<dd>Adds an additional required dependency to be loaded. <p><i>composer_package</i> is the name of a Composer package, e.g. &quot;vendor/project&quot;. It is treated as an extra entry in the composer.json &quot;require&quot; section.</p> <p>This option can be repeated to add multiple dependencies.</p> </dd> 
<dt><b>--suggest</b> <i>composer_package</i></dt> 
<dd>Adds an additional suggested dependency to be (optionally) loaded. <p><i>composer_package</i> is the name of a Composer package, e.g. &quot;vendor/project&quot;. It is treated as an extra entry in the composer.json &quot;suggest&quot; section.</p> <p>This option can be repeated to add multiple dependencies.</p> </dd> 
<dt><b>--require-file</b> <i>file</i></dt> 
<dd>Adds an additional file to be loaded. <p>The <i>file</i> path will be adapted to <b>--basedir</b>, if given. It is treated as an extra entry in the composer.json &quot;autoload.files&quot; section.</p> <p>This option can be repeated to add multiple files.</p> </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Generate a template with dependency autoloading:</dt> 
<dd>phpabtpl composer.json &gt;autoload.php.tpl</dd> 
<dt>Generate a template for an autoloader to be placed in the &quot;src&quot; directory:</dt> 
<dd>phpabtpl --basedir src composer.json &gt;autoload.php.tpl</dd> 
<dt>Generate a template with manually specified dependencies:</dt> 
<dd>phpabtpl --require proj1/pack1 --require-file src/autoload.php</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>debian/pkg-php-tools-autoloaders</i></dt> 
<dd>Autoloaders that are not correctly identified by <b>phpabtpl</b> by default can be manually specified in this file. <p>The format is a set of lines, with each line having the following fields:</p> </dd>
</dl> <dl> 
<dt><i>vendor_name</i></dt> 
<dd>The Composer package's vendor name (e.g. &quot;vendor&quot; in &quot;vendor/project&quot;).</dd> 
<dt><i>project_name</i></dt> 
<dd>The Composer package's project name (e.g. &quot;project&quot; in &quot;vendor/project&quot;).</dd> 
<dt><i>autoloader_path</i></dt> 
<dd>The corresponding autoloader file (e.g. &quot;Vendor/Project/autoload.php&quot;).</dd>
</dl> <p>It can be installed in <b>/usr/share/pkg-php-tools/autoloaders/</b><i>package</i>.</p>
