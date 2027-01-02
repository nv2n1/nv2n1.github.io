---
title: "dotnet-test(1)"
name: "dotnet-test"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet-test/"
description: "dotnet-test – .NET test driver used to execute unit tests."
---

<h2>dotnet test</h2>
<p><b>This article applies to:</b> ✔️ .NET 6 SDK and later versions</p> <h2>NAME</h2>
<p>dotnet-test - .NET test driver used to execute unit tests.</p> <h2>DESCRIPTION</h2>
<p>The dotnet test command builds the solution and runs the tests with either VSTest or Microsoft Testing Platform (MTP). The test runner you use determines the available command-line options and behavior.</p> <p>Test runner selection is available starting with .NET 10 SDK. In earlier versions of .NET, tests are always executed with VSTest.</p> <h3>Choosing a test runner</h3>
<p>To enable Microsoft.Testing.Platform (MTP), you need to specify the test runner in the global.json file:</p>
<dl> 
 
<dd> <pre>{
    &quot;test&quot;: {
        &quot;runner&quot;: &quot;Microsoft.Testing.Platform&quot;
    }
}
    </pre> </dd>
</dl> <p>VSTest is a valid value for test runner. It is the current default and can be omitted.</p>
<p>The dotnet test experience for MTP is only supported in Microsoft.Testing.Platform version 1.7 and later.</p> <h3>Test runner documentation</h3>
<p>The available command-line options, behavior, and capabilities differ depending on which test runner you use:</p>
<dl> 
<dt>•</dt> 
<dd><b>dotnet test with VSTest</b> - The traditional test platform, available in .NET 6 SDK and later. This is the default and only test runner in versions earlier than .NET 10 SDK. Provides comprehensive test discovery, filtering, and result reporting capabilities.</dd> 
<dt>•</dt> 
<dd><b>dotnet test with MTP</b> - The modern testing platform, available in .NET 10 SDK and later. Offers faster test execution and more flexible test module selection.</dd>
</dl> <p>[!TIP] For conceptual documentation about dotnet test, see Testing with dotnet test.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>Testing with dotnet test</dd> 
<dt>•</dt> 
<dd>dotnet test with VSTest</dd> 
<dt>•</dt> 
<dd>dotnet test with MTP</dd> 
<dt>•</dt> 
<dd>Frameworks and Targets</dd> 
<dt>•</dt> 
<dd>.NET Runtime Identifier (RID) catalog</dd>
</dl>
