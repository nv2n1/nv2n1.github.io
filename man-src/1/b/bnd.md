---
title: "bnd(1)"
name: "bnd"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bnd/"
description: "bnd – Create and diagnose OSGi bundles."
---

<p>bnd – Create and diagnose OSGi bundles.</p> <h2>SYNOPSIS</h2>
<p>bnd [general-options] [cmd] [cmd-options]</p><p>bnd [general-options] &lt;file&gt;.jar</p><p>bnd [general-options] &lt;file&gt;.bnd</p><h2>DESCRIPTION</h2>
<p>The bnd tool helps you create and diagnose OSGi bundles. The key functions are:</p>

<pre> * Show the manifest and JAR contents of a bundle
 * Wrap a JAR so that it becomes a bundle
 * Create a Bundle from a specification and a class path
 * Verify the validity of the manifest entries
</pre> <h2>GENERAL OPTIONS</h2>
<dl> 
<dt>--failok</dt> 
<dd>Same as the property --failok. The current run will create a JAR file even if there were errors.</dd> 
<dt>--exceptions</dt> 
<dd>Will print the exception when the software has ran into a bad exception and bails out. Normally only a message is printed. For debugging or diagnostic reasons, the exception stack trace can be very helpful.</dd> 
<dt>-f, --full</dt> 
<dd>Do full</dd> 
<dt>-p, --project &lt;string&gt;</dt> 
<dd>Identify another project</dd> 
<dt>-t, --test</dt> 
<dd>Build for test</dd> 
<dt>-o, --output &lt;string&gt;</dt> 
<dd>Specify the output file path. The default is output.jar in the current directory</dd>
</dl> <h2>COMMANDS</h2>
<p>Available commands:
<br/> action - Execute an action on a repo, or if no name is give, list
<br/> the actions
<br/> add - Add a workspace, or a project or a plugin to the workspace
<br/> baseline - Compare a newer bundle to a baselined bundle and provide
<br/> versioning advice
<br/> bash - Generate autocompletion file for bash
<br/> bnd - The swiss army tool for OSGi
<br/> bootstrap - Interactive gogo shell
<br/> bsn2url - From a set of bsns, create a list of urls if found in the repo
<br/> build - Build a project. This will create the jars defined in the
<br/> bnd.bnd and sub-builders.
<br/> buildx - Build project, is deprecated but here for backward
<br/> compatibility
<br/> bump - Bumps the version of a project
<br/> changes - Show the changes in this release of bnd
<br/> clean - Clean a project
<br/> compile - Compile a project or the workspace
<br/> convert - Converter to different formats
<br/> copy -
<br/> create - Create jar, used to support backward compatible java jar
<br/> commands
<br/> debug - Show a lot of info about the project you're in
<br/> defaults -
<br/> deliverables - Show all deliverables from this workspace. with their
<br/> current version and path.
<br/> diff - Diff jars
<br/> digest - Digests a number of files
<br/> do - Execute a file based on its extension. Supported
<br/> extensions are: bnd (build), bndrun (run), and jar (print)
<br/> eclipse - Show info about the current directory's eclipse project
<br/> ees - Show the Execution Environments of a JAR
<br/> enroute - OSGi enRoute commands to maintain bnd workspaces (create
<br/> workspace, add project, etc)
<br/> export -
<br/> extract - Extract files from a JAR file, equivalent jar command
<br/> x[vf] (syntax supported)
<br/> find - Go through the exports and/or imports and match the given
<br/> exports/imports globs. If they match, print the file,
<br/> package and version.
<br/> flatten - Flatten a bundle by expanding all entries on the
<br/> Bundle-ClassPath
<br/> grep - Grep the manifest of bundles/jar files.
<br/> info - Show key project variables
<br/> junit - Test a project with plain JUnit
<br/> macro - Show macro value
<br/> maven - Maven bundle command
<br/> nexus -
<br/> package - Package a bnd or bndrun file into a single jar that
<br/> executes with java -jar &lt;&gt;.jar
<br/> plugins -
<br/> print - Printout the JAR
<br/> profile - Profile management. A profile is a JAR that only contains
<br/> packages and capabilities
<br/> project - Execute a Project action, or if no parms given, show
<br/> information about the project
<br/> release - Release this project
<br/> remote -
<br/> remove - Remove a project or a plugin from the workspace
<br/> repo - Manage the repositories
<br/> resolve -
<br/> run - Run a project in the OSGi launcher
<br/> runtests - Run OSGi tests and create report
<br/> schema - Highly specialized function to create an overview of
<br/> package deltas in ees
<br/> select - Helps finding information in a set of JARs by filtering on
<br/> manifest data and printing out selected information.
<br/> settings - Set bnd/jpm global variables
<br/> source - Merge a binary jar with its sources. It is possible to
<br/> specify source path
<br/> sync - Execute a Project action, or if no parms given, show
<br/> information about the project
<br/> syntax - Access the internal bnd database of keywords and options
<br/> test - Test a project according to an OSGi test
<br/> type - List files int a JAR file, equivalent jar command t[vf]
<br/> (syntax supported)
<br/> verify - Verify jars
<br/> version - Show version information about bnd
<br/> view - View a resource from a JAR file.
<br/> wrap - Wrap a jar
<br/> xref - Show a cross references for all classes in a set of jars.</p> <h2>SEE ALSO</h2>
<p>&lt;https://github.com/bndtools/bnd&gt;</p>
