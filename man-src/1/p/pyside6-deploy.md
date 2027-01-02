---
title: "pyside6-deploy(1)"
name: "pyside6-deploy"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pyside6-deploy/"
description: "pyside6-deploy – deploy"
---

<p>pyside6-deploy – deploy</p> <h2>DESCRIPTION</h2>
<p>usage: deploy.py [-h] [-c CONFIG_FILE] [--init] [-v] [--dry-run]</p>
<dl> 
 
<dd>[--keep-deployment-files] [-f] [--name NAME] [--extra-ignore-dirs EXTRA_IGNORE_DIRS] [--extra-modules EXTRA_MODULES] [--mode {onefile,standalone}] [--nuitka-version NUITKA_VERSION] [main_file]</dd>
</dl>
<p>This tool deploys PySide6 to desktop (Windows, Linux, macOS) platforms. The following types of executables are produced as per the platform: Windows = .exe macOS = .app Linux = .bin</p> <h3>positional arguments:</h3>
<dl> 
<dt>main_file</dt> 
<dd>Path to main python file</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-c</b>, <b>--config-file</b> CONFIG_FILE</dt> 
<dd>Path to the .spec config file</dd> 
<dt><b>--init</b></dt> 
<dd>Create pysidedeploy.spec file, if it doesn't already exists</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Run in verbose mode</dd> 
<dt><b>--dry-run</b></dt> 
<dd>Show the commands to be run</dd> 
<dt><b>--keep-deployment-files</b></dt> 
<dd>Keep the generated deployment files generated</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Force all input prompts</dd> 
<dt><b>--name</b> NAME</dt> 
<dd>Application name</dd> 
<dt><b>--extra-ignore-dirs</b> EXTRA_IGNORE_DIRS</dt> 
<dd>Comma-separated directory names inside the project dir. These directories will be skipped when searching for Python files relevant to the project. Example usage: <b>--extra-ignore-dirs</b>=<i>doc</i>,translations</dd> 
<dt><b>--extra-modules</b> EXTRA_MODULES</dt> 
<dd>Comma-separated list of Qt modules to be added to the application, in case they are not found automatically. This occurs when you have 'import PySide6' in your code instead 'from PySide6 import &lt;module&gt;'. The module name is specified by either omitting the prefix of Qt or including it. Example usage 1: <b>--extramodules</b>=<i>Network</i>,Svg Example usage 2: <b>--extramodules</b>=<i>QtNetwork</i>,QtSvg</dd> 
<dt><b>--mode</b> {onefile,standalone}</dt> 
<dd>The mode in which the application is deployed. The options are: onefile, standalone. The default value is onefile. This options translates to the mode Nuitka uses to create the executable. macOS by default uses the <b>--standalone</b> option.</dd> 
<dt><b>--nuitka-version</b> NUITKA_VERSION</dt> 
<dd>Override the Nuitka version to install for deployment, e.g. <b>--nuitka-version</b>=<i>4</i>.0</dd>
</dl>
