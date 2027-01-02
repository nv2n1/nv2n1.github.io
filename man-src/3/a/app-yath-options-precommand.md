---
title: "App::Yath::Options::PreCommand(3)"
name: "app-yath-options-precommand"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-yath-options-precommand/"
description: "App::Yath::Options::PreCommand – Options for yath before command is specified."
---

<p>App::Yath::Options::PreCommand – Options for yath before command is specified.</p> <h2>DESCRIPTION</h2>
<p>This is qhere many pe-commnd options are defined.</p> <h2>PROVIDED OPTIONS</h2> <h3>YATH OPTIONS (PRE-COMMAND)</h3>
<p><i>Developer</i></p>
<dl> 
<dt>--dev-lib</dt> 
 
<dt>--dev-lib=lib</dt> 
 
<dt>-D</dt> 
 
<dt>-D=lib</dt> 
 
<dt>-Dlib</dt> 
 
<dt>--no-dev-lib</dt> 
<dd>Add paths to @INC before loading ANYTHING. This is what you use if you are developing yath or yath plugins to make sure the yath script finds the local code instead of the installed versions of the same code. You can provide an argument (-Dfoo) to provide a custom path, or you can just use -D without and arg to add lib, blib/lib and blib/arch. <p>Can be specified multiple times</p> </dd>
</dl>
<p><i>Environment</i></p>
<dl> 
<dt>--persist-dir ARG</dt> 
 
<dt>--persist-dir=ARG</dt> 
 
<dt>--no-persist-dir</dt> 
<dd>Where to find persistence files.</dd> 
<dt>--persist-file ARG</dt> 
 
<dt>--persist-file=ARG</dt> 
 
<dt>--pfile ARG</dt> 
 
<dt>--pfile=ARG</dt> 
 
<dt>--no-persist-file</dt> 
<dd>Where to find the persistence file. The default is /{system-tempdir}/project-yath-persist.json. If no project is specified then it will fall back to the current directory. If the current directory is not writable it will default to /tmp/yath-persist.json which limits you to one persistent runner on your system.</dd> 
<dt>--project ARG</dt> 
 
<dt>--project=ARG</dt> 
 
<dt>--project-name ARG</dt> 
 
<dt>--project-name=ARG</dt> 
 
<dt>--no-project</dt> 
<dd>This lets you provide a label for your current project/codebase. This is best used in a .yath.rc file. This is necessary for a persistent runner.</dd>
</dl>
<p><i>Plugins</i></p>
<dl> 
<dt>--no-scan-plugins</dt> 
 
<dt>--no-no-scan-plugins</dt> 
<dd>Normally yath scans for and loads all App::Yath::Plugin::* modules in order to bring in command-line options they may provide. This flag will disable that. This is useful if you have a naughty plugin that is loading other modules when it should not.</dd> 
<dt>--plugins PLUGIN</dt> 
 
<dt>--plugins +App::Yath::Plugin::PLUGIN</dt> 
 
<dt>--plugins PLUGIN=arg1,arg2,...</dt> 
 
<dt>--plugin PLUGIN</dt> 
 
<dt>--plugin +App::Yath::Plugin::PLUGIN</dt> 
 
<dt>--plugin PLUGIN=arg1,arg2,...</dt> 
 
<dt>-pPLUGIN</dt> 
 
<dt>--no-plugins</dt> 
<dd>Load a yath plugin. <p>Can be specified multiple times</p> </dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Test2-Harness can be found at <i>http://github.com/Test-More/Test2-Harness/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright 2020 Chad Granum &lt;exodist7@gmail.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
