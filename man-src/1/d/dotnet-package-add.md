---
title: "dotnet-package-add(1)"
name: "dotnet-package-add"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet-package-add/"
description: "dotnet-package-add – Adds or updates a package reference in a project file."
---

<h2>dotnet package add</h2>
<p><b>This article applies to:</b> ✔️ .NET 6 SDK and later versions</p> <h2>NAME</h2>
<p>dotnet-package-add - Adds or updates a package reference in a project file.</p> <p>If you’re using .NET 9 SDK or earlier, use the “verb first” form (dotnet-add-package) instead. The “noun first” form was introduced in .NET 10. For more information, see More consistent command order.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet package add &lt;PACKAGE_NAME&gt;
    [-f|--framework &lt;FRAMEWORK&gt;] [--interactive] [--project &lt;PROJECT&gt;]
    [-n|--no-restore] [--package-directory &lt;PACKAGE_DIRECTORY&gt;]
    [--prerelease] [-s|--source &lt;SOURCE&gt;] [-v|--version &lt;VERSION&gt;]
dotnet package add -h|--help
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The dotnet package add command provides a convenient option to add or update a package reference in a project file. When you run the command, there’s a compatibility check to ensure the package is compatible with the frameworks in the project. If the check passes and the package isn’t referenced in the project file, a &lt;PackageReference&gt; element is added to the project file. If the check passes and the package is already referenced in the project file, the &lt;PackageReference&gt; element is updated to the latest compatible version. After the project file is updated, dotnet restore is run.</p>
<p>For example, adding Microsoft.EntityFrameworkCore to <i>ToDo.csproj</i> produces output similar to the following example:</p>
<dl> 
 
<dd> <pre>  Determining projects to restore...
  Writing C:\Users\username\AppData\Local\Temp\tmp24A8.tmp
info : Adding PackageReference for package 'Microsoft.EntityFrameworkCore' into project 'C:\ToDo\ToDo.csproj'.
info :   CACHE https://api.nuget.org/v3/registration5-gz-semver2/microsoft.entityframeworkcore/index.json
info :   GET https://pkgs.dev.azure.com/dnceng/9ee6d478-d288-47f7-aacc-f6e6d082ae6d/_packaging/516521bf-6417-457e-9a9c-0a4bdfde03e7/nuget/v3/registrations2-semver2/microsoft.entityframeworkcore/index.json
info :   CACHE https://api.nuget.org/v3/registration5-gz-semver2/microsoft.entityframeworkcore/page/0.0.1-alpha/3.1.3.json
info :   CACHE https://api.nuget.org/v3/registration5-gz-semver2/microsoft.entityframeworkcore/page/3.1.4/7.0.0-preview.2.22153.1.json
info :   CACHE https://api.nuget.org/v3/registration5-gz-semver2/microsoft.entityframeworkcore/page/7.0.0-preview.3.22175.1/7.0.0-preview.3.22175.1.json
info :   NotFound https://pkgs.dev.azure.com/dnceng/9ee6d478-d288-47f7-aacc-f6e6d082ae6d/_packaging/516521bf-6417-457e-9a9c-0a4bdfde03e7/nuget/v3/registrations2-semver2/microsoft.entityframeworkcore/index.json 257ms
info : Restoring packages for C:\ToDo\ToDo.csproj...
info : Package 'Microsoft.EntityFrameworkCore' is compatible with all the specified frameworks in project 'C:\ToDo\ToDo.csproj'.
info : PackageReference for package 'Microsoft.EntityFrameworkCore' version '6.0.4' added to file 'C:\ToDo\ToDo.csproj'.
info : Writing assets file to disk. Path: C:\ToDo\obj\project.assets.json
log  : Restored C:\ToDo\ToDo.csproj (in 171 ms).
    </pre> </dd>
</dl>
<p>The <i>ToDo.csproj</i> file now contains a &lt;PackageReference&gt; element for the referenced package.</p>
<dl> 
 
<dd> <pre>&lt;PackageReference Include=&quot;Microsoft.EntityFrameworkCore&quot; Version=&quot;6.0.4&quot; /&gt;
    </pre> </dd>
</dl>
<p>If the project is onboarded onto Central Package Management (CPM) (https://devblogs.microsoft.com/nuget/introducing-central-package-management/) the &lt;PackageVersion&gt; element in the Directory.Packages.props file is added/updated and the &lt;PackageReference&gt; element is added to the project file.</p>
<p>The following scenarios are currently supported. These examples assume that the latest version of Microsoft.EntityFrameworkCore is 6.0.4. Additional scenarios related to CPM are documented in this design spec (https://github.com/NuGet/Home/pull/11915).</p>
<p>Scenario 1: &lt;PackageReference&gt; does not exist in the project file, &lt;PackageVersion&gt; element does not exist in the Directory.Packages.props file, and the version argument is not passed from the commandline.</p>
<p>CLI command that is executed: dotnet package add Microsoft.EntityFrameworkCore --project ToDo.csproj</p>
<p>The &lt;PackageVersion&gt; element is added to the Directory.Packages.props file.</p>
<dl> 
 
<dd> <pre>&lt;PackageVersion Include=&quot;Microsoft.EntityFrameworkCore&quot; Version=&quot;6.0.4&quot; /&gt;
    </pre> </dd>
</dl>
<p>The &lt;PackageReference&gt; element is added to the project file.</p>
<dl> 
 
<dd> <pre>&lt;PackageReference Include=&quot;Microsoft.EntityFrameworkCore&quot; /&gt;
    </pre> </dd>
</dl>
<p>Scenario 2: &lt;PackageReference&gt; does not exist in the project file, &lt;PackageVersion&gt; element does not exist in the Directory.Packages.props file, and the version argument is passed from the commandline.</p>
<p>CLI command that is executed: dotnet package add Microsoft.EntityFrameworkCore --version 5.0.4 --project ToDo.csproj</p>
<p>The &lt;PackageVersion&gt; element is added to the Directory.Packages.props file.</p>
<dl> 
 
<dd> <pre>&lt;PackageVersion Include=&quot;Microsoft.EntityFrameworkCore&quot; Version=&quot;5.0.4&quot; /&gt;
    </pre> </dd>
</dl>
<p>The &lt;PackageReference&gt; element is added to the project file.</p>
<dl> 
 
<dd> <pre>&lt;PackageReference Include=&quot;Microsoft.EntityFrameworkCore&quot; /&gt;
    </pre> </dd>
</dl>
<p>Scenario 3: &lt;PackageReference&gt; does not exist in the project file, &lt;PackageVersion&gt; element does exist in the Directory.Packages.props file, and the version argument is not passed from the commandline.</p>
<p>CLI command that is executed: dotnet package add Microsoft.EntityFrameworkCore --project ToDo.csproj</p>
<p>The &lt;PackageVersion&gt; element is added to the Directory.Packages.props file.</p>
<dl> 
 
<dd> <pre>&lt;PackageVersion Include=&quot;Microsoft.EntityFrameworkCore&quot; Version=&quot;6.0.4&quot; /&gt;
    </pre> </dd>
</dl>
<p>The &lt;PackageReference&gt; element is added to the project file.</p>
<dl> 
 
<dd> <pre>&lt;PackageReference Include=&quot;Microsoft.EntityFrameworkCore&quot; /&gt;
    </pre> </dd>
</dl>
<p>Scenario 4: &lt;PackageReference&gt; does not exist in the project file, &lt;PackageVersion&gt; element does exist in the Directory.Packages.props file, and the version argument is passed from the commandline.</p>
<p>CLI command that is executed: dotnet package add Microsoft.EntityFrameworkCore --version 5.0.4 --project ToDo.csproj</p>
<p>The &lt;PackageVersion&gt; element is added to the Directory.Packages.props file.</p>
<dl> 
 
<dd> <pre>&lt;PackageVersion Include=&quot;Microsoft.EntityFrameworkCore&quot; Version=&quot;5.0.4&quot; /&gt;
    </pre> </dd>
</dl>
<p>The &lt;PackageReference&gt; element is added to the project file.</p>
<dl> 
 
<dd> <pre>&lt;PackageReference Include=&quot;Microsoft.EntityFrameworkCore&quot; /&gt;
    </pre> </dd>
</dl> <h3>Implicit restore</h3>
<p>You don’t have to run dotnet restore because it’s run implicitly by all commands that require a restore to occur, such as dotnet new, dotnet build, dotnet run, dotnet test, dotnet publish, and dotnet pack. To disable implicit restore, use the --no-restore option.</p>
<p>The dotnet restore command is still useful in certain scenarios where explicitly restoring makes sense, such as continuous integration builds in Azure DevOps Services or in build systems that need to explicitly control when the restore occurs.</p>
<p>For information about how to manage NuGet feeds, see the dotnet restore documentation.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt>•</dt> 
<dd><b>PROJECT</b><b></b></dd>
</dl> <p>Specifies the project file. If not specified, the command searches the current directory for one.</p> <dl> 
<dt>•</dt> 
<dd><b>PACKAGE_NAME</b><b></b></dd>
</dl> <p>The package reference to add.</p> <h2>OPTIONS</h2>
<dl> 
<dt>•</dt> 
<dd><b>-f|--framework &lt;FRAMEWORK&gt;</b><b></b></dd>
</dl> <p>Adds a package reference only when targeting a specific framework.</p> <p><b>-?|-h|--help</b><b></b></p>
<p>Prints out a description of how to use the command.</p>
<p><b>--interactive</b><b></b></p>
<p>Allows the command to stop and wait for user input or action. For example, to complete authentication.</p>
<dl> 
<dt>•</dt> 
<dd><b>-n|--no-restore</b><b></b></dd>
</dl> <p>Adds a package reference without performing a restore preview and compatibility check.</p> <dl> 
<dt>•</dt> 
<dd><b>--package-directory &lt;PACKAGE_DIRECTORY&gt;</b><b></b></dd>
</dl> <p>The directory where to restore the packages. The default package restore location is %userprofile%\.nuget\packages on Windows and ~/.nuget/packages on macOS and Linux. For more information, see Managing the global packages, cache, and temp folders in NuGet.</p> <dl> 
<dt>•</dt> 
<dd><b>--prerelease</b><b></b></dd>
</dl> <p>Allows prerelease packages to be installed.</p> <dl> 
<dt>•</dt> 
<dd><b>-s|--source &lt;SOURCE&gt;</b><b></b></dd>
</dl> <p>The URI of the NuGet package source to use during the restore operation.</p> <dl> 
<dt>•</dt> 
<dd><b>-v|--version &lt;VERSION&gt;</b><b></b></dd>
</dl> <p>Version of the package. See NuGet package versioning.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd>Add Microsoft.EntityFrameworkCore NuGet package to a project:</dd>
<dd> <pre>dotnet package add Microsoft.EntityFrameworkCore
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Add a specific version of a package to a project:</dd>
<dd> <pre>dotnet package add Microsoft.Azure.DocumentDB.Core -v 1.0.0 --project ToDo.csproj
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Add a package using a specific NuGet source:</dd>
<dd> <pre>dotnet package add Microsoft.AspNetCore.StaticFiles -s https://dotnet.myget.org/F/dotnet-core/api/v3/index.json
    </pre> </dd></dl> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>Managing the global packages, cache, and temp folders in NuGet</dd> 
<dt>•</dt> 
<dd>NuGet package versioning</dd>
</dl>
