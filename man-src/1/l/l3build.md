---

title: "l3build(1)"
name: "l3build"
section: "1"
letter: "l"
url: "/docs/linux/man/1-l3build/"
description: "l3build - Checking and building packages"
---

<p>l3build</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage l3build &lt;target&gt; [&lt;options&gt;] [&lt;names&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;l3build&quot; module is designed to support the development of high-quality LaTeX code by providing:</p>
<p> <br/> * A unit testing system</p>
<p> <br/> * Automated typesetting of code sources</p>
<p> <br/> * A reliable packaging system for CTAN releases</p>
<p>The bundle consists of a Lua script to run the tasks and a &quot;.tex&quot; file which provides the testing environment. These were originally developed for supporting LaTeX development but are designed such that they can be readily used by others. Full documentation is provided.</p>
 <h2>COMMANDS</h2>
<p>Valid targets are: <br/> check Runs all automated tests <br/> clean Cleans out directory tree <br/> ctan Creates CTAN-ready archive <br/> doc Typesets all documentation files <br/> install Installs files into the local texmf tree <br/> manifest Creates a manifest file <br/> save Saves test validation log <br/> tag Updates release tags in files <br/> uninstall Uninstalls files from the local texmf tree <br/> unpack Unpacks the source files into the build tree <br/> upload Sends archive to CTAN for public release</p>
 <h2>OPTIONS</h2>
<p>Valid options are: <br/> --config|-c Sets the config(s) used for running tests <br/> --date|-d Sets the date to insert into sources <br/> --debug Runs target in debug mode <br/> --dev Use the development LaTeX format <br/> --dirty Skips cleaning up the test area <br/> --dry-run Dry run for install or upload <br/> --email Email address of CTAN uploader <br/> --engine|-e Sets the engine(s) to use for running test <br/> --epoch Sets the epoch for tests and typesetting <br/> --file|-F Takes the upload announcement from the given file <br/> --first Name of first test to run <br/> --full Installs all files <br/> --halt-on-error|-H Stops running tests after the first failure <br/> --help|-h Prints this message and exits <br/> --last Name of last test to run <br/> --message|-m Text for upload announcement message <br/> --quiet|-q Suppresses TeX output when unpacking <br/> --rerun Skips setup: simply reruns tests <br/> --show-log-on-error Shows the full log of the failure with 'halt-on-error' <br/> --show-saves|-S Shows the invocation to update failing .tlg files <br/> --shuffle Shuffles order of tests <br/> --stdengine|-s Run tests with the std engine (config dependent) <br/> --texmfhome Location of user texmf tree <br/> --version Prints version information and exits</p>
 <h2>SEE ALSO</h2>
<p>Full manual available via 'texdoc l3build'.</p>
<p>Repository : https://github.com/latex3/l3build</p>
<p>Bug tracker : https://github.com/latex3/l3build/issues</p> <h2>AUTHORS</h2>
<p>Copyright (C) 2014-2026 The LaTeX Project</p>
