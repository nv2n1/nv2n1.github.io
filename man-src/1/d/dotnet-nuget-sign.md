---
title: "dotnet-nuget-sign(1)"
name: "dotnet-nuget-sign"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet-nuget-sign/"
description: "dotnet-nuget-sign – Signs all the NuGet packages matching the first argument with a certificate."
---

<h2>dotnet nuget sign</h2>
<p><b>This article applies to:</b> ✔️ .NET 6 SDK and later versions</p> <h2>NAME</h2>
<p>dotnet-nuget-sign - Signs all the NuGet packages matching the first argument with a certificate.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet nuget sign [&lt;package-path(s)&gt;]
    [--certificate-path &lt;PATH&gt;]
    [--certificate-store-name &lt;STORENAME&gt;]
    [--certificate-store-location &lt;STORELOCATION&gt;]
    [--certificate-subject-name &lt;SUBJECTNAME&gt;]
    [--certificate-fingerprint &lt;FINGERPRINT&gt;]
    [--certificate-password &lt;PASSWORD&gt;]
    [--hash-algorithm &lt;HASHALGORITHM&gt;]
    [-o|--output &lt;OUTPUT DIRECTORY&gt;]
    [--overwrite]
    [--timestamp-hash-algorithm &lt;HASHALGORITHM&gt;]
    [--timestamper &lt;TIMESTAMPINGSERVER&gt;]
    [-v|--verbosity &lt;LEVEL&gt;]
dotnet nuget sign -h|--help
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The dotnet nuget sign command signs all the packages matching the first argument with a certificate. The certificate with the private key can be obtained from a file or from a certificate installed in a certificate store by providing a subject name or a SHA-1 fingerprint.</p> <p>This command requires a certificate root store that’s valid for both code signing and timestamping. Also, this command might not be supported on some combinations of operating system and .NET SDK. For more information, see NuGet signed package verification.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt>•</dt> 
<dd><b>package-path(s)</b><b></b></dd>
</dl> <p>Specifies the file path to the package(s) to be signed. Multiple arguments can be passed in to sign multiple packages.</p> <h2>OPTIONS</h2>
<dl> 
<dt>•</dt> 
<dd><b>--certificate-path &lt;PATH&gt;</b><b></b></dd>
</dl> <p>Specifies the file path to the certificate to be used in signing the package.</p> <p>This option currently supports only PKCS12 (PFX) files that contain the certificate’s private key.</p> <dl> 
<dt>•</dt> 
<dd><b>--certificate-store-name &lt;STORENAME&gt;</b><b></b></dd>
</dl> <p>Specifies the name of the X.509 certificate store to use to search for the certificate. Defaults to :::no-loc text=“&quot;My&quot;”:::, the X.509 certificate store for personal certificates. This option should be used when specifying the certificate via --certificate-subject-name or --certificate-fingerprint options.</p> <dl> 
<dt>•</dt> 
<dd><b>--certificate-store-location &lt;STORELOCATION&gt;</b><b></b></dd>
</dl> <p>Specifies the name of the X.509 certificate store use to search for the certificate. Defaults to :::no-loc text=“&quot;CurrentUser&quot;”:::, the X.509 certificate store used by the current user. This option should be used when specifying the certificate via --certificate-subject-name or --certificate-fingerprint options.</p> <dl> 
<dt>•</dt> 
<dd><b>--certificate-subject-name &lt;SUBJECTNAME&gt;</b><b></b></dd>
</dl> <p>Specifies the subject name of the certificate used to search a local certificate store for the certificate. The search is a case-insensitive string comparison using the supplied value, which finds all certificates with the subject name containing that string, regardless of other subject values. The certificate store can be specified by --certificate-store-name and --certificate-store-location options.</p> <p>This option currently supports only a single matching certificate in the result. If there are multiple matching certificates in the result, or no matching certificate in the result, the sign command will fail.</p> <dl> 
<dt>•</dt> 
<dd><b>--certificate-fingerprint &lt;FINGERPRINT&gt;</b><b></b></dd>
</dl> <p>Specifies the fingerprint of the certificate used to search a local certificate store for the certificate.</p>
<p>Starting with .NET 9, this option can be used to specify the SHA-1, SHA-256, SHA-384, or SHA-512 fingerprint of the certificate. However, a NU3043 warning is raised when a SHA-1 certificate fingerprint is used because it’s no longer considered secure. In .NET 10 and later versions, the warning is elevated to an error. Only SHA-2 family fingerprints (SHA-256, SHA-384, and SHA-512) are supported.</p>
<p>All pre-.NET 9 versions of the .NET SDK continue to accept only SHA-1 certificate fingerprint.</p> <dl> 
<dt>•</dt> 
<dd><b>--certificate-password &lt;PASSWORD&gt;</b><b></b></dd>
</dl> <p>Specifies the certificate password, if needed. If a certificate is password protected but no password is provided, the sign command will fail.</p> <p>The sign command only supports non-interactive mode. There won’t be any prompt for a password at runtime.</p> <dl> 
<dt>•</dt> 
<dd><b>--hash-algorithm &lt;HASHALGORITHM&gt;</b><b></b></dd>
</dl> <p>Hash algorithm to be used to sign the package. Defaults to SHA256. Possible values are SHA256, SHA384, and SHA512.</p> <dl> 
<dt>•</dt> 
<dd><b>-o|--output</b><b></b></dd>
</dl> <p>Specifies the directory where the signed package should be saved. If this option isn’t specified, by default the original package is overwritten by the signed package.</p> <dl> 
<dt>•</dt> 
<dd><b>--overwrite</b><b></b></dd>
</dl> <p>Indicate that the current signature should be overwritten. By default the command will fail if the package already has a signature.</p> <dl> 
<dt>•</dt> 
<dd><b>--timestamp-hash-algorithm &lt;HASHALGORITHM&gt;</b><b></b></dd>
</dl> <p>Hash algorithm to be used by the RFC 3161 timestamp server. Defaults to SHA256.</p> <dl> 
<dt>•</dt> 
<dd><b>--timestamper &lt;TIMESTAMPINGSERVER&gt;</b><b></b></dd>
</dl> <p>URL to an RFC 3161 timestamping server.</p> <p><b>-v|--verbosity &lt;LEVEL&gt;</b><b></b></p>
<p>Sets the verbosity level of the command. Allowed values are q[uiet], m[inimal], n[ormal], d[etailed], and diag[nostic]. The default is minimal. For more information, see &lt;xref:Microsoft.Build.Framework.LoggerVerbosity&gt;.</p>
<p><b>-?|-h|--help</b><b></b></p>
<p>Prints out a description of how to use the command.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd>Sign <i>foo.nupkg</i> with certificate <i>cert.pfx</i> (not password protected):</dd>
<dd> <pre>dotnet nuget sign foo.nupkg --certificate-path cert.pfx
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Sign <i>foo.nupkg</i> with certificate <i>cert.pfx</i> (password protected):</dd>
<dd> <pre>dotnet nuget sign foo.nupkg --certificate-path cert.pfx --certificate-password password
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Sign <i>foo.nupkg</i> with certificate (password protected) matches with the specified SHA-256 fingerprint in the default certificate store (CurrentUser):</dd>
<dd> <pre>dotnet nuget sign foo.nupkg --certificate-fingerprint B2C40F2F8775D7B7EBEB76BD5A9D3A4BC3F4B8A4D8D7C5F8A4C6B3E7A9E2D5F1 --certificate-password password
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Sign <i>foo.nupkg</i> with certificate (password protected) matches with the specified subject name :::no-loc text=“&quot;Test certificate for testing signing&quot;”::: in the default certificate store (CurrentUser):</dd>
<dd> <pre>dotnet nuget sign foo.nupkg --certificate-subject-name &quot;Test certificate for testing signing&quot; --certificate-password password
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Sign <i>foo.nupkg</i> with certificate (password protected) matches with the specified SHA-256 fingerprint in the certificate store CurrentUser:</dd>
<dd> <pre>dotnet nuget sign foo.nupkg --certificate-fingerprint B2C40F2F8775D7B7EBEB76BD5A9D3A4BC3F4B8A4D8D7C5F8A4C6B3E7A9E2D5F1 --certificate-password password --certificate-store-location CurrentUser --certificate-store-name Root
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Sign multiple NuGet packages - <i>foo.nupkg</i> and <i>all .nupkg files in the directory specified</i> with certificate <i>cert.pfx</i> (not password protected):</dd>
<dd> <pre>dotnet nuget sign foo.nupkg c:\mydir\*.nupkg --certificate-path cert.pfx
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Sign <i>foo.nupkg</i> with certificate <i>cert.pfx</i> (password protected), and timestamp with http://timestamp.test:</dd>
<dd> <pre>dotnet nuget sign foo.nupkg --certificate-path cert.pfx --certificate-password password --timestamper http://timestamp.test
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Sign <i>foo.nupkg</i> with certificate <i>cert.pfx</i> (not password protected) and save the signed package under specified directory:</dd>
<dd> <pre>dotnet nuget sign foo.nupkg --certificate-path cert.pfx --output c:\signed\
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Sign <i>foo.nupkg</i> with certificate <i>cert.pfx</i> (not password protected) and overwrite the current signature if the package is already signed:</dd>
<dd> <pre>dotnet nuget sign foo.nupkg --certificate-path cert.pfx --overwrite
    </pre> </dd></dl>
