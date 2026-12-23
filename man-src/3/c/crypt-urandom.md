---
title: "Crypt::URandom(3)"
name: "crypt-urandom"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-urandom/"
description: "Crypt::URandom – Provide non blocking randomness"
---

<p>Crypt::URandom – Provide non blocking randomness</p> <h2>VERSION</h2>
<p>This document describes Crypt::URandom version 0.55</p> <h2>SYNOPSIS</h2>
<pre><code>    use Crypt::URandom();
    my $random_string_50_bytes_long = Crypt::URandom::urandom(50);</code></pre><p>OR</p><pre><code>    use Crypt::URandom qw( urandom );
    my $random_string_50_bytes_long = urandom(50);</code></pre><h2>DESCRIPTION</h2>
<p>This Module is intended to provide an interface to the strongest available source of non-blocking randomness on the current platform. Platforms currently supported are anything supporting <b><a href="/docs/linux/man/2-getrandom/">getrandom</a></b>(2), /dev/urandom and versions of Windows greater than or equal to Windows 2000.</p> <h2>SUBROUTINES/METHODS</h2>
<dl> 
<dt>&quot;urandom&quot;</dt> 
<dd>This function accepts an integer and returns a string of the same size filled with random data. It will throw an exception if the requested amount of random data is not returned. The first call will initialize the native cryptographic libraries (if necessary) and load all the required Perl libraries. This call is a buffered read on non Win32 platforms that do not support <b><a href="/docs/linux/man/2-getrandom/">getrandom</a></b>(2) or equivalent.</dd> 
<dt>&quot;urandom_ub&quot;</dt> 
<dd>This function accepts an integer and returns a string of the same size filled with random data. It will throw an exception if the requested amount of random data is not returned. The first call will initialize the native cryptographic libraries (if necessary) and load all the required Perl libraries. This call is a unbuffered sysread on non Win32 platforms that do not support <b><a href="/docs/linux/man/2-getrandom/">getrandom</a></b>(2) or equivalent.</dd> 
<dt>&quot;getrandom&quot;</dt> 
<dd>This function accepts an integer and returns a string of the same size filled with random data on platforms that implement <b><a href="/docs/linux/man/2-getrandom/">getrandom</a></b>(2). It will throw an exception if the requested amount of random data is not returned. This is NOT portable across all operating systems, but is made available if high-speed generation of random numbers is required. If an integer is not supplied as an argument, this function will return a empty string as a result (the same as if the integer 0 is supplied as an argument)</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>&quot;No secure alternative for random number generation for Win32 versions older than W2K&quot;</dt> 
<dd>The module cannot run on versions of Windows earlier than Windows 2000 as there is no cryptographic functions provided by the operating system.</dd> 
<dt>&quot;Could not import CryptAcquireContext&quot;</dt> 
<dd>The module was unable to load the CryptAcquireContextA function from the advapi32 dynamic library. The advapi32 library cannot probably be loaded.</dd> 
<dt>&quot;CryptAcquireContext failed&quot;</dt> 
<dd>The module was unable to call the CryptAcquireContextA function from the advapi32 dynamic library.</dd> 
<dt>&quot;Could not import CryptGenRandom&quot;</dt> 
<dd>The module was unable to load the CryptGenRandom function from the advapi32 dynamic library.</dd> 
<dt>&quot;Could not import SystemFunction036&quot;</dt> 
<dd>The module was unable to load the SystemFunction036 function from the advapi32 dynamic library.</dd> 
<dt>&quot;The length argument must be supplied and must be an integer&quot;</dt> 
<dd>The get method must be called with an integer argument to describe how many random bytes are required.</dd> 
<dt>&quot;CryptGenRandom failed&quot;</dt> 
<dd>The Windows 2000 CryptGenRandom method call failed to generate the required amount of randomness</dd> 
<dt>&quot;RtlGenRand failed&quot;</dt> 
<dd>The post Windows 2000 RtlGenRand method call failed to generate the required amount of randomness</dd> 
<dt>&quot;Only read n bytes from path&quot;</dt> 
<dd>The /dev/urandom device did not return the desired amount of random bytes</dd> 
<dt>&quot;Failed to read from path&quot;</dt> 
<dd>The /dev/urandom device returned an error when being read from</dd> 
<dt>&quot;Failed to open path&quot;</dt> 
<dd>The /dev/urandom device returned an error when being opened</dd>
</dl> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>Crypt::URandom requires no configuration files or environment variables.</p>
<p>If the environment variable CRYPT_URANDOM_BUILD_DEBUG is specified when running &quot;perl Makefile.PL&quot; or &quot;make test&quot; AND <b><a href="/docs/linux/man/2-getrandom/">getrandom</a></b>(2) or it's equivalents cannot be detected, extra debug will be shown to show the failures to detect these functions.</p> <h2>DEPENDENCIES</h2>
<p>If the platform is Win32, the Win32::API module will be required. Otherwise no other modules other than those provided by perl will be required</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>To report a bug, or view the current list of bugs, please visit &lt;https://github.com/david-dick/crypt-urandom/issues&gt;</p> <h2>AUTHOR</h2>
<p>David Dick &quot;&lt;ddick@cpan.org&gt;&quot;</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>The Win32::API code for interacting with Microsoft's CryptoAPI &lt;https://en.wikipedia.org/wiki/Microsoft_CryptoAPI&gt; was copied with extreme gratitude from Crypt::Random::Source::Strong::Win32 by Max Kanat-Alexander &lt;https://metacpan.org/author/MKANAT&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2025, David Dick &quot;&lt;ddick@cpan.org&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
