---
title: "App::Yath::Script(3)"
name: "app-yath-script"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-yath-script/"
description: "App::Yath::Script – Script initialization and utility functions for Test2::Harness"
---

<p>App::Yath::Script – Script initialization and utility functions for Test2::Harness</p> <h2>SYNOPSIS</h2>
<p>The "yath" script uses this module as its entry point:</p><pre><code>    #!/usr/bin/perl
    use strict;
    use warnings;
    BEGIN {
        return if $^C;
        require App::Yath::Script;
        App::Yath::Script::do_begin();
    }
    exit(App::Yath::Script::do_runtime());</code></pre><h2>DESCRIPTION</h2>
<p>This module provides the initial entry point for the &quot;yath&quot; script. It handles script discovery, configuration loading, version detection, and delegation to version-specific script modules (&quot;App::Yath::Script::V{X}&quot;).</p>
<p>During the &quot;BEGIN&quot; phase, do_begin() locates &quot;.yath.rc&quot; and &quot;.yath.user.rc&quot; configuration files, determines the harness version to use, and delegates to the appropriate &quot;App::Yath::Script::V{X}&quot; module. At runtime, do_runtime() hands off execution to that module.</p> <h3>Version Detection</h3>
<p>A version may come from any of these sources, in priority order: an explicit &quot;V#&quot; / &quot;v#&quot; as the first CLI argument, the rc files found walking upward from the cwd, a working-copy checkout under &quot;./lib/App/Yath/Script/V#.pm&quot;, or finally the highest &quot;App::Yath::Script::V#&quot; module installed in @INC. &quot;V0&quot; is reserved for script validation, is never auto-selected, and must be requested explicitly.</p>
<p>When walking upward, each directory is scanned in this order:</p>
<dl> 
<dt>1.</dt> 
<dd>A &quot;.yath.rc&quot; symlink whose target filename matches &quot;.yath.v#.rc&quot; / &quot;.yath.V#.rc&quot; -- the version is extracted from the target name. This lets projects keep a stable &quot;.yath.rc&quot; name while pointing at the versioned file.</dd> 
<dt>2.</dt> 
<dd>Explicitly versioned files &quot;.yath.v#.rc&quot; / &quot;.yath.V#.rc&quot; -- the highest version present in the directory wins, both for the chosen rc file and the captured version.</dd> 
<dt>3.</dt> 
<dd>A plain &quot;.yath.rc&quot; (not a symlink to a versioned file) -- the rc file is used but <b>no version is captured</b>; the caller falls through to the checkout / @INC sources above.</dd>
</dl>
<p>The same priority applies to user-level configuration (&quot;.yath.user.rc&quot; / &quot;.yath.user.v#.rc&quot;).</p>
<p>If both project-level and user-level rc files capture a version, the user-level version takes precedence. This allows individual developers to override the project-level version when needed.</p>
<p>When an explicit &quot;V#&quot; is given on the CLI, the lookup prefers a matching versioned rc file but falls back to a plain &quot;.yath.rc&quot; / &quot;.yath.user.rc&quot; if no versioned file is found.</p> <h2>PRIMARY API</h2>
<p>These are the main entry points used by the &quot;yath&quot; script:</p>
<dl> 
<dt><b>do_begin()</b></dt> 
<dd>Called during &quot;BEGIN&quot;. Discovers the script path, injects include paths, loads &quot;.yath.rc&quot; / &quot;.yath.user.rc&quot; configuration files, determines the harness version, and delegates to &quot;App::Yath::Script::V{X}-&gt;do_begin(...)&quot;.</dd> 
<dt>$exit = <b>do_runtime()</b></dt> 
<dd>Called after &quot;BEGIN&quot;. Delegates to &quot;App::Yath::Script::V{X}-&gt;do_runtime()&quot; and returns the exit code.</dd>
</dl> <h2>EXPORTS</h2>
<p>All exports are optional (via Importer).</p>
<dl> 
<dt>$script_file = <b>script()</b></dt> 
<dd>Returns the path to the currently executing script file.</dd> 
<dt>$yath_module = <b>module()</b></dt> 
<dd>Returns the name of the currently loaded &quot;App::Yath::Script::V{X}&quot; module.</dd> 
<dt>do_exec(\@argv)</dt> 
<dd>Re-executes the current script with the given arguments. Sets the &quot;T2_HARNESS_INCLUDES&quot; environment variable to preserve the current @INC.</dd> 
<dt>$clean_path = clean_path($path)</dt> 
 
<dt>$clean_path = clean_path($path, $absolute)</dt> 
<dd>Converts a path to an absolute, normalized form. By default resolves symbolic links using &quot;realpath&quot;. Pass a false second argument to skip realpath resolution.</dd> 
<dt>$full_path = find_in_updir($file)</dt> 
<dd>Searches for a file starting from the current directory and moving up through parent directories until found. Returns the full path to the file or &quot;undef&quot; if not found.</dd> 
<dt>$file = mod2file($mod)</dt> 
<dd>Converts a module name (e.g., &quot;App::Yath::Script&quot;) to a file path (e.g., &quot;App/Yath/Script.pm&quot;).</dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Test2-Harness can be found at &lt;http://github.com/Test-More/Test2-Harness/&gt;.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist7@gmail.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://dev.perl.org/licenses/&gt;</p>
