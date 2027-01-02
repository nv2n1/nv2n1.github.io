---
title: "dotnet-watch(1)"
name: "dotnet-watch"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet-watch/"
description: "dotnet-watch – Restarts or hot reloads the specified application, or runs a specified dotnet command, when changes in source code are detected."
---

<h2>dotnet watch</h2>
<p><b>This article applies to:</b> ✔️ .NET 6 SDK and later versions</p> <h2>NAME</h2>
<p>dotnet-watch - Restarts or hot reloads the specified application, or runs a specified dotnet command, when changes in source code are detected.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet watch [&lt;command&gt;]
  [--artifacts-path &lt;ARTIFACTS_DIR&gt;] [--disable-build-servers]
  [--list] [--no-hot-reload] [--no-self-contained]
  [--non-interactive] [--project &lt;PROJECT&gt;] [--sc|--self-contained]
  [-q|--quiet] [-v|--verbose] [--version]
  [--] &lt;forwarded arguments&gt;
dotnet watch -?|-h|--help
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The dotnet watch command is a file watcher. When it detects a change, it runs the dotnet run command or a specified dotnet command. If it runs dotnet run, and the change is supported for hot reload, it hot reloads the specified application. If the change isn’t supported, it restarts the application. This process enables fast iterative development from the command line.</p>
<p>While running dotnet watch, you can force the app to rebuild and restart by pressing Ctrl+R in the command shell. This feature is available only while the app is running. For example, if you run dotnet watch on a console app that ends before you press Ctrl+R, pressing Ctrl+R has no effect. However, in that case dotnet watch is still watching files and will restart the app if a file is updated.</p> <h3>Response compression</h3>
<p>If dotnet watch runs for an app that uses response compression, the tool can’t inject the browser refresh script. The .NET 7 and later version of the tool displays a warning message like the following:</p> <p>warn: Microsoft.AspNetCore.Watch.BrowserRefresh.BrowserRefreshMiddleware[4]</p>
<p>Unable to configure browser refresh script injection on the response. This may have been caused by the response’s Content-Encoding: `br'. Consider disabling response compression.</p> <p>As an alternative to disabling response compression, manually add the browser refresh JavaScript reference to the app’s pages:</p>
<dl> 
 
<dd> <pre>@if (Environment.GetEnvironmentVariable(&quot;__ASPNETCORE_BROWSER_TOOLS&quot;) is not null)
{
    &lt;script src=&quot;/_framework/aspnetcore-browser-refresh.js&quot;&gt;&lt;/script&gt;
}
    </pre> </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt>•</dt> 
<dd><b>&lt;command&gt;</b><b></b></dd>
</dl> <p>In .NET 7 SDK and earlier, dotnet watch can run any command that is dispatched via the dotnet executable, such as built-in CLI commands and global tools. If you can run dotnet &lt;command&gt;, you can run dotnet watch &lt;command&gt;.</p>
<p>In .NET 8 SDK and later, dotnet watch can run dotnet run, dotnet build, or dotnet test. Specify run, build, or test for &lt;command&gt;.</p>
<p>If the child command isn’t specified, the default is run for dotnet run.</p> <dl> 
<dt>•</dt> 
<dd><b>&lt;forwarded arguments&gt;</b><b></b></dd>
</dl> <p>Arguments provided after a double dash (--) are passed to the child dotnet process. If you’re running dotnet watch run, these arguments are options for dotnet run. If you’re running dotnet watch test, these arguments are options for dotnet test.</p> <h2>OPTIONS</h2>
<p><b>--artifacts-path &lt;ARTIFACTS_DIR&gt;</b><b></b></p>
<p>All build output files from the executed command will go in subfolders under the specified path, separated by project. For more information see Artifacts Output Layout. This option and the value provided must be explicitly cascaded in any dotnet command that depends on the output of another dotnet command, for example, when using dotnet build --no-restore and dotnet publish --no-build. Available since .NET 8 SDK.</p>
<p><b>--disable-build-servers</b><b></b></p>
<p>Forces the command to ignore any persistent build servers. This option provides a consistent way to disable all use of build caching, which forces a build from scratch. A build that doesn’t rely on caches is useful when the caches might be corrupted or incorrect for some reason. Available since .NET 7 SDK.</p>
<dl> 
<dt>•</dt> 
<dd><b>--list</b><b></b></dd>
</dl> <p>Lists all discovered files without starting the watcher.</p> <p><b>--no-self-contained</b><b></b></p>
<p>Publish your application as a framework-dependent application. A compatible .NET runtime must be installed on the target machine to run your application.</p>
<dl> 
<dt>•</dt> 
<dd><b>--no-hot-reload</b><b></b></dd>
</dl> <p>Suppress hot reload for supported apps.</p> <dl> 
<dt>•</dt> 
<dd><b>--non-interactive</b><b></b></dd>
</dl> <p>Runs dotnet watch in non-interactive mode. Use this option to prevent console input from being requested. When hot reload is enabled and a rude edit is detected, dotnet watch restarts the app. Available since .NET 7 SDK.</p> <dl> 
<dt>•</dt> 
<dd><b>--project &lt;PATH&gt;</b><b></b></dd>
</dl> <p>Specifies the path of the project file to run (folder only or including the project file name). If not specified, it defaults to the current directory.</p> <p><b>--sc|--self-contained</b><b></b></p>
<p>Publish the .NET runtime with your application so the runtime doesn’t need to be installed on the target machine.</p>
<dl> 
<dt>•</dt> 
<dd><b>-q|--quiet</b><b></b></dd>
</dl> <p>Suppresses all output that is generated by the dotnet watch command except warnings and errors. The option is not passed on to child commands. For example, output from dotnet restore and dotnet run continues to be output.</p> <dl> 
<dt>•</dt> 
<dd><b>-v|--verbose</b><b></b></dd>
</dl> <p>Shows verbose output for debugging.</p> <dl> 
<dt>•</dt> 
<dd><b>--version</b><b></b></dd>
</dl> <p>Shows the version of dotnet watch.</p> <dl> 
<dt>•</dt> 
<dd><b>--</b><b></b></dd>
</dl> <p>The double-dash option (`–') can be used to delimit dotnet watch options from arguments that will be passed to the child process. Its use is optional. When the double-dash option isn’t used, dotnet watch considers the first unrecognized argument to be the beginning of arguments that it should pass into the child dotnet process.</p> <p><b>-?|-h|--help</b><b></b></p>
<p>Prints out a description of how to use the command.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>dotnet watch uses the following environment variables:</p>
<dl> 
<dt>•</dt> 
<dd><b>DOTNET_HOTRELOAD_NAMEDPIPE_NAME</b><b></b></dd>
</dl> <p>This value is configured by dotnet watch when the app is to be launched, and it specifies the named pipe.</p> <dl> 
<dt>•</dt> 
<dd><b>DOTNET_USE_POLLING_FILE_WATCHER</b><b></b></dd>
</dl> <p>When set to 1 or true, dotnet watch uses a polling file watcher instead of &lt;xref:System.IO.FileSystemWatcher?displayProperty=nameWithType&gt;. Polling is required for some file systems, such as network shares, Docker mounted volumes, and other virtual file systems. The &lt;xref:Microsoft.Extensions.FileProviders.PhysicalFileProvider&gt; class uses DOTNET_USE_POLLING_FILE_WATCHER to determine whether the &lt;xref:Microsoft.Extensions.FileProviders.PhysicalFileProvider.Watch*?displayProperty=nameWithType&gt; method will rely on the &lt;xref:Microsoft.Extensions.FileProviders.Physical.PollingFileChangeToken&gt;.</p> <dl> 
<dt>•</dt> 
<dd><b>DOTNET_WATCH</b><b></b></dd>
</dl> <p>dotnet watch sets this variable to 1 on all child processes that it launches.</p> <dl> 
<dt>•</dt> 
<dd><b>DOTNET_WATCH_AUTO_RELOAD_WS_HOSTNAME</b><b></b></dd>
</dl> <p>As part of dotnet watch, the browser refresh server mechanism reads this value to determine the WebSocket host environment. The value 127.0.0.1 is replaced by localhost, and the http:// and https:// schemes are replaced with ws:// and wss:// respectively.</p> <dl> 
<dt>•</dt> 
<dd><b>DOTNET_WATCH_ITERATION</b><b></b></dd>
</dl> <p>dotnet watch sets this variable to 1 and increments by one each time a file is changed and the command restarts or hot reloads the application.</p> <dl> 
<dt>•</dt> 
<dd><b>DOTNET_WATCH_SUPPRESS_BROWSER_REFRESH</b><b></b></dd>
</dl> <p>When set to 1 or true, dotnet watch won’t refresh browsers when it detects file changes.</p> <dl> 
<dt>•</dt> 
<dd><b>DOTNET_WATCH_SUPPRESS_EMOJIS</b><b></b></dd>
</dl> <p>With the .NET SDK 6.0.300 and later, dotnet watch emits non-ASCII characters to the console, as shown in the following example:</p>
<dl> 
 
<dd> <pre>dotnet watch 🔥 Hot reload enabled. For a list of supported edits, see https://aka.ms/dotnet/hot-reload.
  💡 Press &quot;Ctrl + R&quot; to restart.
dotnet watch 🔧 Building...
dotnet watch 🚀 Started
dotnet watch ⌚ Exited
dotnet watch ⏳ Waiting for a file to change before restarting dotnet...
    </pre> </dd>
</dl>
<p>On certain console hosts, these characters may appear garbled. To avoid seeing garbled characters, set this variable to 1 or true.</p> <dl> 
<dt>•</dt> 
<dd><b>DOTNET_WATCH_SUPPRESS_LAUNCH_BROWSER</b><b></b></dd>
</dl> <p>When set to 1 or true, dotnet watch won’t launch or refresh browsers for web apps that have launchBrowser configured in <i>launchSettings.json</i>.</p> <dl> 
<dt>•</dt> 
<dd><b>DOTNET_WATCH_SUPPRESS_MSBUILD_INCREMENTALISM</b><b></b></dd>
</dl> <p>By default, dotnet watch optimizes the build by avoiding certain operations, such as running restore or re-evaluating the set of watched files on every file change. If this variable is set to 1 or true, these optimizations are disabled.</p> <dl> 
<dt>•</dt> 
<dd><b>DOTNET_WATCH_SUPPRESS_STATIC_FILE_HANDLING</b><b></b></dd>
</dl> <p>When set to 1 or true, dotnet watch won’t do special handling for static content files. dotnet watch sets MSBuild property DotNetWatchContentFiles to false.</p> <dl> 
<dt>•</dt> 
<dd><b>DOTNET_WATCH_RESTART_ON_RUDE_EDIT</b><b></b></dd>
</dl> <p>When set to 1 or true, dotnet watch will always restart on rude edits instead of asking.</p> <h3>Files watched by default</h3>
<p>dotnet watch watches all items in the Watch item group in the project file. By default, this group includes all items in the Compile and EmbeddedResource groups. dotnet watch also scans the entire graph of project references and watches all files within those projects.</p>
<p>By default, the Compile and EmbeddedResource groups include all files matching the following glob patterns:</p>
<dl> 
<dt>•</dt> 
<dd>**/*.cs</dd> 
<dt>•</dt> 
<dd>*.csproj</dd> 
<dt>•</dt> 
<dd>**/*.resx</dd> 
<dt>•</dt> 
<dd>Content files in web apps: wwwroot/**</dd>
</dl>
<p>By default, <i>.config</i>, and <i>.json</i> files don’t trigger a dotnet watch restart because the configuration system has its own mechanisms for handling configuration changes.</p>
<p>Files can be added to the watch list or removed from the list by editing the project file. Files can be specified individually or by using glob patterns.</p> <h3>Watch additional files</h3>
<p>More files can be watched by adding items to the Watch group. For example, the following markup extends that group to include JavaScript files:</p>
<dl> 
 
<dd> <pre>&lt;ItemGroup&gt;
  &lt;Watch Include=&quot;**\*.js&quot; Exclude=&quot;node_modules\**\*;**\*.js.map;obj\**\*;bin\**\*&quot; /&gt;
&lt;/ItemGroup&gt;
    </pre> </dd>
</dl> <h3>Ignore specified files and folders</h3>
<p>Use the Watch=&quot;false&quot; attribute to ignore specified files. Use the DefaultItemExcludes property to ignore folders or files from being watched.</p>
<p>To prevent dotnet watch from watching files, use the Compile and EmbeddedResource items with the Watch=&quot;false&quot; attribute, as shown in the following example:</p>
<dl> 
 
<dd> <pre>&lt;ItemGroup&gt;
  &lt;Compile Update=&quot;Generated.cs&quot; Watch=&quot;false&quot; /&gt;
  &lt;EmbeddedResource Update=&quot;Strings.resx&quot; Watch=&quot;false&quot; /&gt;
&lt;/ItemGroup&gt;
    </pre> </dd>
</dl>
<p>dotnet watch ignores project references that have the Watch=&quot;false&quot; attribute, as shown in the following example:</p>
<dl> 
 
<dd> <pre>&lt;ItemGroup&gt;
  &lt;ProjectReference Include=&quot;..\ClassLibrary1\ClassLibrary1.csproj&quot; Watch=&quot;false&quot; /&gt;
&lt;/ItemGroup&gt;
    </pre> </dd>
</dl>
<p>Starting in .NET 10, use the DefaultItemExcludes property to exclude entire folders or file patterns from being watched by dotnet watch. This approach is useful when you want to exclude files that aren’t relevant to compilation or files that trigger unwanted restarts or reloads.</p>
<p>For example, files in the App_Data folder of ASP.NET Core applications might change while the app runs, causing unnecessary page reloads. Exclude this folder from being watched:</p>
<dl> 
 
<dd> <pre>&lt;PropertyGroup&gt;
  &lt;DefaultItemExcludes&gt;$(DefaultItemExcludes);**/App_Data/**&lt;/DefaultItemExcludes&gt;
&lt;/PropertyGroup&gt;
    </pre> </dd>
</dl>
<p>Exclude multiple patterns by separating them with semicolons:</p>
<dl> 
 
<dd> <pre>&lt;PropertyGroup&gt;
  &lt;DefaultItemExcludes&gt;$(DefaultItemExcludes);**/App_Data/**;**/temp/**;**/*.log&lt;/DefaultItemExcludes&gt;
&lt;/PropertyGroup&gt;
    </pre> </dd>
</dl>
<p>The DefaultItemExcludes property affects all default item types, like Compile and EmbeddedResource. The Watch=&quot;false&quot; attribute provides finer control over specific files or project references.</p>
<p>For more information, see the DefaultItemExcludes reference.</p> <h3>Advanced configuration</h3>
<p>dotnet watch performs a design-time build to find items to watch. When this build is run, dotnet watch sets the property DotNetWatchBuild=true. This property can be used as shown in the following example:</p>
<dl> 
 
<dd> <pre>&lt;ItemGroup Condition=&quot;'$(DotNetWatchBuild)'=='true'&quot;&gt;
  &lt;!-- only included in the project when dotnet-watch is running --&gt;
&lt;/ItemGroup&gt;
    </pre> </dd>
</dl> <h3>Hot Reload</h3>
<p>Starting in .NET 6 SDK, dotnet watch includes support for <i>hot reload</i>. Hot reload is a feature that lets you apply changes to a running app without having to rebuild and restart it. The changes may be to code files or static assets, such as stylesheet files and JavaScript files. This feature streamlines the local development experience, as it gives immediate feedback when you modify your app.</p>
<p>For information about app types and .NET versions that support hot reload, see Supported .NET app frameworks and scenarios.</p> <h3>Rude edits</h3>
<p>When a file is modified, dotnet watch determines if the app can be hot reloaded. If it can’t be hot reloaded, the change is called a <i>rude edit</i> and dotnet watch asks if you want to restart the app:</p>
<dl> 
 
<dd> <pre>dotnet watch ⌚ Unable to apply hot reload because of a rude edit.
  ❔ Do you want to restart your app - Yes (y) / No (n) / Always (a) / Never (v)?
    </pre> </dd> 
<dt>•</dt> 
<dd><b>Yes</b>: Restarts the app.</dd> 
<dt>•</dt> 
<dd><b>No</b>: Leaves the app running without the changes applied.</dd> 
<dt>•</dt> 
<dd><b>Always</b>: Restarts the app and doesn’t prompt anymore for rude edits.</dd> 
<dt>•</dt> 
<dd><b>Never</b>: Leaves the app running without the changes applied and doesn’t prompt anymore for rude edits.</dd>
</dl>
<p>For information about what kinds of changes are considered rude edits, see Edit code and continue debugging and Unsupported changes to code.</p>
<p>To disable hot reload when you run dotnet watch, use the --no-hot-reload option, as shown in the following example:</p>
<p>.NET CLI dotnet watch --no-hot-reload</p> <h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd>Run dotnet run for the project in the current directory whenever source code changes:</dd>
<dd> <pre>dotnet watch
    </pre> </dd></dl>
<p>Or:</p>
<dl> 
 
<dd> <pre>dotnet watch run
    </pre> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Run dotnet test for the project in the current directory whenever source code changes:</dd>
<dd> <pre>dotnet watch test
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Run dotnet run --project ./HelloWorld.csproj whenever source code changes:</dd>
<dd> <pre>dotnet watch run --project  ./HelloWorld.csproj
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Run dotnet run -- arg0 for the project in the current directory whenever source code changes:</dd>
<dd> <pre>dotnet watch run -- arg0
    </pre> </dd></dl>
<p>Or:</p>
<dl> 
 
<dd> <pre>dotnet watch -- run arg0
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>Tutorial: Develop ASP.NET Core apps using a file watcher</dd> 
<dt>•</dt> 
<dd>Hot reload in Visual Studio</dd> 
<dt>•</dt> 
<dd>Hot reload supported apps</dd> 
<dt>•</dt> 
<dd>Hot reload supported code changes</dd> 
<dt>•</dt> 
<dd>Hot reload test execution</dd> 
<dt>•</dt> 
<dd>Hot reload support for ASP.NET Core</dd>
</dl>
