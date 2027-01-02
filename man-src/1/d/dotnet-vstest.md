---
title: "dotnet-vstest(1)"
name: "dotnet-vstest"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet-vstest/"
description: "dotnet-vstest – Runs tests from the specified assemblies."
---

<h2>dotnet vstest</h2>
<p><b>This article applies to:</b> ✔️ .NET 6 SDK and later versions</p> <p>The dotnet vstest command is superseded by dotnet test, which can now be used to run assemblies. See dotnet test.</p> <h2>NAME</h2>
<p>dotnet-vstest - Runs tests from the specified assemblies.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet vstest [&lt;TEST_FILE_NAMES&gt;] [--Blame] [--Collect:&lt;DATA_COLLECTOR_NAME&gt;]
    [--Diag:&lt;PATH_TO_LOG_FILE&gt;] [-e|--Environment:&lt;NAME=&quot;VALUE&quot;&gt;]
    [--Framework:&lt;FRAMEWORK&gt;] [--InIsolation] [-lt|--ListTests:&lt;FILE_NAME&gt;]
    [--logger:&lt;LOGGER_URI/FRIENDLY_NAME&gt;] [--Parallel]
    [--Platform:&lt;PLATFORM_TYPE&gt;] [--ResultsDirectory:&lt;PATH&gt;]
    [--Settings:&lt;SETTINGS_FILE&gt;] [--TestAdapterPath:&lt;PATH&gt;]
    [--TestCaseFilter:&lt;EXPRESSION&gt;] [--Tests:&lt;TEST_NAMES&gt;] [[--] &lt;args&gt;...]
dotnet vstest -?|--Help
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The dotnet vstest command runs the VSTest.Console command-line application to run automated unit tests. The options in this article are forwarded to vstest.console. For the complete list of command-line options, see vstest.console.exe command line options (https://github.com/microsoft/vstest/blob/main/docs/commandline.md).</p> <h2>ARGUMENTS</h2>
<dl> 
<dt>•</dt> 
<dd><b>TEST_FILE_NAMES</b><b></b></dd>
</dl> <p>Run tests from the specified assemblies. Separate multiple test assembly names with spaces. Wildcards are supported.</p> <h2>OPTIONS</h2>
<dl> 
<dt>•</dt> 
<dd><b>--Blame</b><b></b></dd>
</dl> <p>Runs the tests in blame mode. This option is helpful in isolating the problematic tests causing test host to crash. It creates an output file in the current directory as <i>Sequence.xml</i> that captures the order of tests execution before the crash.</p> <dl> 
<dt>•</dt> 
<dd><b>--Collect:&lt;DATA_COLLECTOR_NAME&gt;</b><b></b></dd>
</dl> <p>Enables a data collector for the test run. For example, --Collect:&quot;Code Coverage&quot; collects code coverage with the built-in Visual Studio collector, and --Collect:&quot;XPlat Code Coverage&quot; uses the cross-platform Coverlet collector. For more information, see Monitor and analyze test run (https://aka.ms/vstest-collect).</p> <dl> 
<dt>•</dt> 
<dd><b>--Diag:&lt;PATH_TO_LOG_FILE&gt;</b><b></b></dd>
</dl> <p>Enables verbose logs for the test platform. Logs are written to the provided file.</p> <dl> 
<dt>•</dt> 
<dd><b>-e|--Environment:&lt;NAME=&quot;VALUE&quot;&gt;</b><b></b></dd>
</dl> <p>Sets the value of an environment variable for the test host process. Creates the variable if it doesn’t exist, overrides it if it does. Using this option forces the tests to run in an isolated process. Specify the option multiple times to set multiple variables.</p> <dl> 
<dt>•</dt> 
<dd><b>--Framework:&lt;FRAMEWORK&gt;</b><b></b></dd>
</dl> <p>Target .NET Framework version used for test execution. An example of a valid value is .NETFramework,Version=v7.0. Other supported values are Framework40, Framework45, FrameworkCore10, and FrameworkUap10.</p> <dl> 
<dt>•</dt> 
<dd><b>--InIsolation</b><b></b></dd>
</dl> <p>Runs the tests in an isolated process. This makes <i>vstest.console.exe</i> process less likely to be stopped on an error in the tests, but tests may run slower.</p> <dl> 
<dt>•</dt> 
<dd><b>-lt|--ListTests:&lt;FILE_NAME&gt;</b><b></b></dd>
</dl> <p>Lists all discovered tests from the given test container.</p> <dl> 
<dt>•</dt> 
<dd><b>--logger:&lt;LOGGER_URI/FRIENDLY_NAME&gt;</b><b></b></dd>
</dl> <p>Specify a logger for test results.</p>
<dl> 
<dt>•</dt> 
<dd>To publish test results to Team Foundation Server, use the TfsPublisher logger provider:</dd>
<dd> <pre>/logger:TfsPublisher;
    Collection=&lt;team project collection url&gt;;
    BuildName=&lt;build name&gt;;
    TeamProject=&lt;team project name&gt;
    [;Platform=&lt;Defaults to &quot;Any CPU&quot;&gt;]
    [;Flavor=&lt;Defaults to &quot;Debug&quot;&gt;]
    [;RunTitle=&lt;title&gt;]
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>To log results to a Visual Studio Test Results File (TRX), use the trx logger provider. This switch creates a file in the test results directory with given log file name. If LogFileName isn’t provided, a unique file name is created to hold the test results.</dd>
<dd> <pre>/logger:trx [;LogFileName=&lt;Defaults to unique file name&gt;]
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd><b>--Parallel</b><b></b></dd>
</dl> <p>Run tests in parallel. By default, all available cores on the machine are available for use. Specify an explicit number of cores by setting the MaxCpuCount property under the RunConfiguration node in the <i>runsettings</i> file.</p> <dl> 
<dt>•</dt> 
<dd><b>--Platform:&lt;PLATFORM_TYPE&gt;</b><b></b></dd>
</dl> <p>Target platform architecture used for test execution. Valid values are x86, x64, ARM, ARM64, S390x, Ppc64le, RiscV64, and LoongArch64.</p> <dl> 
<dt>•</dt> 
<dd><b>--ResultsDirectory:&lt;PATH&gt;</b><b></b></dd>
</dl> <p>Test results directory will be created in specified path if not exists.</p> <dl> 
<dt>•</dt> 
<dd><b>--Settings:&lt;SETTINGS_FILE&gt;</b><b></b></dd>
</dl> <p>Settings to use when running tests.</p> <dl> 
<dt>•</dt> 
<dd><b>--TestAdapterPath:&lt;PATH&gt;</b><b></b></dd>
</dl> <p>Use custom test adapters from a given path (if any) in the test run.</p> <dl> 
<dt>•</dt> 
<dd><b>--TestCaseFilter:&lt;EXPRESSION&gt;</b><b></b></dd>
</dl> <p>Run tests that match the given expression. &lt;EXPRESSION&gt; is of the format &lt;property&gt;Operator&lt;value&gt;[|&amp;&lt;EXPRESSION&gt;], where Operator is one of =, !=, or ~. Operator ~ has `contains' semantics and is applicable for string properties like DisplayName. Parentheses () are used to group subexpressions. For more information, see TestCase filter (https://github.com/microsoft/vstest/blob/main/docs/filter.md).</p> <dl> 
<dt>•</dt> 
<dd><b>--Tests:&lt;TEST_NAMES&gt;</b><b></b></dd>
</dl> <p>Run tests with names that match the provided values. Separate multiple values with commas.</p> <dl> 
<dt>•</dt> 
<dd><b>-?|--Help</b><b></b></dd>
</dl> <p>Prints out a short help for the command.</p> <dl> 
<dt>•</dt> 
<dd><b>@&lt;file&gt;</b><b></b></dd>
</dl> <p>Reads response file for more options.</p> <dl> 
<dt>•</dt> 
<dd><b>args</b><b></b></dd>
</dl> <p>Specifies extra arguments to pass to the adapter. Arguments are specified as name-value pairs of the form &lt;n&gt;=&lt;v&gt;, where &lt;n&gt; is the argument name and &lt;v&gt; is the argument value. Use a space to separate multiple arguments.</p> <h2>EXAMPLES</h2>
<p>Run tests in <i>mytestproject.dll</i>:</p>
<dl> 
 
<dd> <pre>dotnet vstest mytestproject.dll
    </pre> </dd>
</dl>
<p>Run tests in <i>mytestproject.dll</i>, exporting to custom folder with custom name:</p>
<dl> 
 
<dd> <pre>dotnet vstest mytestproject.dll --logger:&quot;trx;LogFileName=custom_file_name.trx&quot; --ResultsDirectory:custom/file/path
    </pre> </dd>
</dl>
<p>Run tests in <i>mytestproject.dll</i> and <i>myothertestproject.exe</i>:</p>
<dl> 
 
<dd> <pre>dotnet vstest mytestproject.dll myothertestproject.exe
    </pre> </dd>
</dl>
<p>Run TestMethod1 tests:</p>
<dl> 
 
<dd> <pre>dotnet vstest /Tests:TestMethod1
    </pre> </dd>
</dl>
<p>Run TestMethod1 and TestMethod2 tests:</p>
<dl> 
 
<dd> <pre>dotnet vstest /Tests:TestMethod1,TestMethod2
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>VSTest.Console.exe command-line options (Microsoft Learn) - the official Microsoft Learn reference for the VSTest.Console.exe tool, including options that dotnet vstest doesn’t expose. Start here for stable, curated documentation.</dd> 
<dt>•</dt> 
<dd>VSTest.Console.exe command-line options (microsoft/vstest repo) (https://github.com/microsoft/vstest/blob/main/docs/commandline.md) - the source-derived reference in the microsoft/vstest repo. Use it for the most up-to-date option details and internal switches, plus links to related runsettings, filtering, and diagnostics docs.</dd> 
<dt>•</dt> 
<dd>VSTest environment variables (microsoft/vstest) (https://github.com/microsoft/vstest/blob/main/docs/environment-variables.md) - environment variables that VSTest and the test host recognize, such as VSTEST_DUMP_FORCEPROCDUMP and the VSTEST_DOTNET_ROOT_* variables the .NET SDK sets when it launches vstest.console.</dd>
</dl>
