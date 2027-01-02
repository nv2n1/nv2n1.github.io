---
title: "dotnet-sln(1)"
name: "dotnet-sln"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet-sln/"
description: "dotnet-sln – Lists or modifies the projects in a .NET solution file, or migrates the file to an .slnx file."
---

<h2>dotnet sln</h2>
<p><b>This article applies to:</b> ✔️ .NET 6 SDK and later versions</p> <h2>NAME</h2>
<p>dotnet-sln - Lists or modifies the projects in a .NET solution file, or migrates the file to an <i>.slnx</i> file.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet sln [&lt;SOLUTION_FILE&gt;] [command]
dotnet sln [command] -h|--help
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The dotnet sln command provides a convenient way to list and modify projects in a solution file.</p> <h3>Create a solution file</h3>
<p>To use the dotnet sln command, the solution file must already exist. If you need to create one, use the dotnet new command with the sln template name.</p>
<p>The following example creates an <i>.slnx</i> file in the current folder, with the same name as the folder:</p>
<dl> 
 
<dd> <pre>dotnet new sln
    </pre> </dd>
</dl>
<p>The following example creates an <i>.slnx</i> file in the current folder, with the specified file name:</p>
<dl> 
 
<dd> <pre>dotnet new sln --name MySolution
    </pre> </dd>
</dl>
<p>The following example creates an <i>.slnx</i> file in the specified folder, with the same name as the folder:</p>
<dl> 
 
<dd> <pre>dotnet new sln --output MySolution
    </pre> </dd>
</dl> <p>In .NET 9 and earlier versions, dotnet new sln creates an <i>.sln</i> file instead of an <i>.slnx</i> file.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt>•</dt> 
<dd><b>SOLUTION_FILE</b><b></b></dd>
</dl> <p>The solution file to use (either an <i>.sln</i> or <i>.slnx</i> file).</p>
<p>If unspecified, the command searches the current directory for an <i>.sln</i> or <i>.slnx</i> file and, if it finds exactly one, uses that file. If multiple solution files are found, the user is prompted to specify a file explicitly. If none are found, the command fails.</p> <h2>OPTIONS</h2>
<p><b>-?|-h|--help</b><b></b></p>
<p>Prints out a description of how to use the command.</p> <h3>Commands</h3>
<p>The following commands are available:</p>
<dl> 
<dt>•</dt> 
<dd>list</dd> 
<dt>•</dt> 
<dd>add</dd> 
<dt>•</dt> 
<dd>remove</dd> 
<dt>•</dt> 
<dd>migrate</dd>
</dl> <h3>list</h3>
<p>Lists all projects in a solution file.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet sln list [-h|--help]
    </pre> </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt>•</dt> 
<dd><b>SOLUTION_FILE</b><b></b></dd>
</dl> <p>The solution file (<i>.sln</i> or <i>.slnx</i> file) or solution filter (<i>.slnf</i> file) to use.</p>
<p>If unspecified, the command searches the current directory for an <i>.sln</i>, <i>.slnx</i>, or <i>.slnf</i> file and, if it finds exactly one, uses that file. If multiple solution files or filters are found, the user is prompted to specify a file explicitly. If none are found, the command fails.</p>
<p>(Support for <i>.slnf</i> files was added in .NET SDK 9.0.3xx.)</p> <h2>OPTIONS</h2>
<p><b>-?|-h|--help</b><b></b></p>
<p>Prints out a description of how to use the command.</p> <h3>add</h3>
<p>Adds one or more projects to the solution file.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet sln [&lt;SOLUTION_FILE&gt;] add [--in-root] [-s|--solution-folder &lt;PATH&gt;] &lt;PROJECT_PATH&gt; [&lt;PROJECT_PATH&gt;...]
dotnet sln add [-h|--help]
    </pre> </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt>•</dt> 
<dd><b>SOLUTION_FILE</b><b></b></dd>
</dl> <p>The solution file to use (either an <i>.sln</i> or <i>.slnx</i> file).</p>
<p>If unspecified, the command searches the current directory for an <i>.sln</i> or <i>.slnx</i> file and, if it finds exactly one, uses that file. If multiple solution files are found, the user is prompted to specify a file explicitly. If none are found, the command fails.</p> <dl> 
<dt>•</dt> 
<dd><b>PROJECT_PATH</b><b></b></dd>
</dl> <p>The path to the project or projects to add to the solution. Unix/Linux shell globbing pattern (https://en.wikipedia.org/wiki/Glob_(programming)) expansions are processed correctly by the dotnet sln command.</p>
<p>If PROJECT_PATH includes folders that contain the project folder, that portion of the path is used to create solution folders. For example, the following commands create a solution with myapp in solution folder folder1/folder2:</p>
<dl> 
 
<dd> <pre>dotnet new sln
dotnet new console --output folder1/folder2/myapp
dotnet sln add folder1/folder2/myapp
    </pre> </dd>
</dl>
<p>You can override this default behavior by using the --in-root or the -s|--solution-folder &lt;PATH&gt; option.</p> <h2>OPTIONS</h2>
<p><b>-?|-h|--help</b><b></b></p>
<p>Prints out a description of how to use the command.</p>
<dl> 
<dt>•</dt> 
<dd><b>--in-root</b><b></b></dd>
</dl> <p>Places the projects in the root of the solution, rather than creating a solution folder. Can’t be used with -s|--solution-folder.</p> <dl> 
<dt>•</dt> 
<dd><b>-s|--solution-folder &lt;PATH&gt;</b><b></b></dd>
</dl> <p>The destination solution folder path to add the projects to. Can’t be used with --in-root.</p> <h3>remove</h3>
<p>Removes a project or multiple projects from the solution file.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet sln [&lt;SOLUTION_FILE&gt;] remove &lt;PROJECT_PATH|PROJECT_NAME&gt; [&lt;PROJECT_PATH|PROJECT_NAME&gt;...]
dotnet sln [&lt;SOLUTION_FILE&gt;] remove [-h|--help]
    </pre> </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt>•</dt> 
<dd><b>SOLUTION_FILE</b><b></b></dd>
</dl> <p>The solution file to use (either an <i>.sln</i> or <i>.slnx</i> file).</p>
<p>If unspecified, the command searches the current directory for an <i>.sln</i> or <i>.slnx</i> file and, if it finds exactly one, uses that file. If multiple solution files are found, the user is prompted to specify a file explicitly. If none are found, the command fails.</p> <dl> 
<dt>•</dt> 
<dd><b>PROJECT_PATH</b><b> or PROJECT_NAME</b><b></b></dd>
</dl> <p>The path to, or name of, the project or projects to remove from the solution. Unix/Linux shell globbing pattern (https://en.wikipedia.org/wiki/Glob_(programming)) expansions are processed correctly by the dotnet sln command.</p>
<p>If a project name is provided instead of a path, the project in the solution that matches the name, regardless of its path, is removed. If more than one matching project is found in the solution, the command errors out. Omit the project file extension in the name. (Support for removing projects by name was added in .NET 10.)</p> <h2>OPTIONS</h2>
<p><b>-?|-h|--help</b><b></b></p>
<p>Prints out a description of how to use the command.</p> <h3>migrate</h3>
<p>Generates an <i>.slnx</i> solution file from an <i>.sln</i> file.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet sln [&lt;SOLUTION_FILE&gt;] migrate
dotnet sln [&lt;SOLUTION_FILE&gt;] migrate [-h|--help]
    </pre> </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt>•</dt> 
<dd><b>SOLUTION_FILE</b><b></b></dd>
</dl> <p>The <i>.sln</i> solution file to migrate.</p>
<p>If unspecified, the command searches the current directory for an <i>.sln</i> file and, if it finds exactly one, uses that file. If multiple <i>.sln</i> files are found, the user is prompted to specify a file explicitly. If none are found, the command fails.</p>
<p>If you specify an <i>.slnx</i> file instead of an <i>.sln</i> file, or if an <i>.slnx</i> file with the same file name (minus the <i>.sln</i> extension) already exists in the directory, the command fails.</p> <h2>OPTIONS</h2>
<p><b>-?|-h|--help</b><b></b></p>
<p>Prints out a description of how to use the command.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd>List the projects in a solution:</dd>
<dd> <pre>dotnet sln todo.slnx list
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Add a C# project to a solution:</dd>
<dd> <pre>dotnet sln add todo-app/todo-app.csproj
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Remove a C# project from a solution:</dd>
<dd> <pre>dotnet sln remove todo-app/todo-app.csproj
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Add multiple C# projects to the root of a solution:</dd>
<dd> <pre>dotnet sln todo.slnx add todo-app/todo-app.csproj back-end/back-end.csproj --in-root
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Add multiple C# projects to a solution:</dd>
<dd> <pre>dotnet sln todo.slnx add todo-app/todo-app.csproj back-end/back-end.csproj
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Remove multiple C# projects from a solution:</dd>
<dd> <pre>dotnet sln todo.slnx remove todo-app/todo-app.csproj back-end/back-end.csproj
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Add multiple C# projects to a solution using a globbing pattern (Unix/Linux only):</dd>
<dd> <pre>dotnet sln todo.slnx add **/*.csproj
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Add multiple C# projects to a solution using a globbing pattern (Windows PowerShell only):</dd>
<dd> <pre>dotnet sln todo.slnx add (ls -r **/*.csproj)
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Remove multiple C# projects from a solution using a globbing pattern (Unix/Linux only):</dd>
<dd> <pre>dotnet sln todo.slnx remove **/*.csproj
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Remove multiple C# projects from a solution using a globbing pattern (Windows PowerShell only):</dd>
<dd> <pre>dotnet sln todo.slnx remove (ls -r **/*.csproj)
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Generate an <i>.slnx</i> file from a <i>.sln</i> file:</dd>
<dd> <pre>dotnet sln todo.sln migrate
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Create a solution, a console app, and two class libraries. Add the projects to the solution, and use the --solution-folder option of dotnet sln to organize the class libraries into a solution folder.</dd>
<dd> <pre>dotnet new sln -n mysolution
dotnet new console -o myapp
dotnet new classlib -o mylib1
dotnet new classlib -o mylib2
dotnet sln mysolution.slnx add myapp\myapp.csproj
dotnet sln mysolution.slnx add mylib1\mylib1.csproj --solution-folder mylibs
dotnet sln mysolution.slnx add mylib2\mylib2.csproj --solution-folder mylibs
    </pre> </dd></dl>
<p>The following screenshot shows the result in Visual Studio 2019 <b>Solution Explorer</b>:</p>
<p>:::image type=“content” source=“media/dotnet-sln/dotnet-sln-solution-folder.png” alt-text=“Solution Explorer showing class library projects grouped into a solution folder.”:::</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>dotnet/sdk GitHub repo (https://github.com/dotnet/sdk) (.NET CLI source)</dd>
</dl>
