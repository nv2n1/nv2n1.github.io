---
title: "sysexits.h(3)"
name: "sysexits-h"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sysexits-h/"
description: "sysexits.h – exit codes for programs"
---

<p>sysexits.h – exit codes for programs</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sysexits.h&gt;</code></pre><table> <tr> <td><b>#define EX_OK</b></td> <td><b>0</b></td> <td>/*</td> <td>successful termination */</td> </tr> <tr> </tr> <tr> <td><b>#define EX__BASE</b></td> <td><b>64</b></td> <td>/*</td> <td>base value for error messages */</td> </tr> <tr> </tr> <tr> <td><b>#define EX_USAGE</b></td> <td><b>64</b></td> <td>/*</td> <td>command line usage error */</td> </tr> <tr> <td><b>#define EX_DATAERR</b></td> <td><b>65</b></td> <td>/*</td> <td>data format error */</td> </tr> <tr> <td><b>#define EX_NOINPUT</b></td> <td><b>66</b></td> <td>/*</td> <td>cannot open input */</td> </tr> <tr> <td><b>#define EX_NOUSER</b></td> <td><b>67</b></td> <td>/*</td> <td>addressee unknown */</td> </tr> <tr> <td><b>#define EX_NOHOST</b></td> <td><b>68</b></td> <td>/*</td> <td>host name unknown */</td> </tr> <tr> <td><b>#define EX_UNAVAILABLE</b></td> <td><b>69</b></td> <td>/*</td> <td>service unavailable */</td> </tr> <tr> <td><b>#define EX_SOFTWARE</b></td> <td><b>70</b></td> <td>/*</td> <td>internal software error */</td> </tr> <tr> <td><b>#define EX_OSERR</b></td> <td><b>71</b></td> <td>/*</td> <td>system error (e.g., can't fork) */</td> </tr> <tr> <td><b>#define EX_OSFILE</b></td> <td><b>72</b></td> <td>/*</td> <td>critical OS file missing */</td> </tr> <tr> <td><b>#define EX_CANTCREAT</b></td> <td><b>73</b></td> <td>/*</td> <td>can't create (user) output file */</td> </tr> <tr> <td><b>#define EX_IOERR</b></td> <td><b>74</b></td> <td>/*</td> <td>input/output error */</td> </tr> <tr> <td><b>#define EX_TEMPFAIL</b></td> <td><b>75</b></td> <td>/*</td> <td>temp failure; user is invited to retry */</td> </tr> <tr> <td><b>#define EX_PROTOCOL</b></td> <td><b>76</b></td> <td>/*</td> <td>remote error in protocol */</td> </tr> <tr> <td><b>#define EX_NOPERM</b></td> <td><b>77</b></td> <td>/*</td> <td>permission denied */</td> </tr> <tr> <td><b>#define EX_CONFIG</b></td> <td><b>78</b></td> <td>/*</td> <td>configuration error */</td> </tr> <tr> </tr> <tr> <td><b>#define EX__MAX</b></td> <td>...</td> <td>/*</td> <td>maximum listed value */</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>A few programs exit with the following error codes.</p>
<p>The successful exit is always indicated by a status of <b>0</b>, or <b>EX_OK</b> (equivalent to <b>EXIT_SUCCESS</b> from <i>&lt;stdlib.h&gt;</i>). Error numbers begin at <b>EX__BASE</b> to reduce the possibility of clashing with other exit statuses that random programs may already return. The meaning of the code is approximately as follows:</p>
<dl> 
<dt><b>EX_USAGE</b></dt> 
<dd>The command was used incorrectly, e.g., with the wrong number of arguments, a bad flag, bad syntax in a parameter, or whatever.</dd> 
<dt><b>EX_DATAERR</b></dt> 
<dd>The input data was incorrect in some way. This should only be used for user's data and not system files.</dd> 
<dt><b>EX_NOINPUT</b></dt> 
<dd>An input file (not a system file) did not exist or was not readable. This could also include errors like &quot;No message&quot; to a mailer (if it cared to catch it).</dd> 
<dt><b>EX_NOUSER</b></dt> 
<dd>The user specified did not exist. This might be used for mail addresses or remote logins.</dd> 
<dt><b>EX_NOHOST</b></dt> 
<dd>The host specified did not exist. This is used in mail addresses or network requests.</dd> 
<dt><b>EX_UNAVAILABLE</b></dt> 
<dd>A service is unavailable. This can occur if a support program or file does not exist. This can also be used as a catch-all message when something you wanted to do doesn't work, but you don't know why.</dd> 
<dt><b>EX_SOFTWARE</b></dt> 
<dd>An internal software error has been detected. This should be limited to non-operating system related errors if possible.</dd> 
<dt><b>EX_OSERR</b></dt> 
<dd>An operating system error has been detected. This is intended to be used for such things as &quot;cannot fork&quot;, &quot;cannot create pipe&quot;, or the like. It includes things like <b><a href="/docs/linux/man/2-getuid/">getuid</a></b>(2) returning a user that does not exist in the <b><a href="/docs/linux/man/5-passwd/">passwd</a></b>(5) file.</dd> 
<dt><b>EX_OSFILE</b></dt> 
<dd>Some system file (e.g., <i>/etc/passwd</i>, <i>/etc/utmp</i>, etc.) does not exist, cannot be opened, or has some sort of error (e.g., syntax error).</dd> 
<dt><b>EX_CANTCREAT</b></dt> 
<dd>A (user specified) output file cannot be created.</dd> 
<dt><b>EX_IOERR</b></dt> 
<dd>An error occurred while doing I/O on some file.</dd> 
<dt><b>EX_TEMPFAIL</b></dt> 
<dd>Temporary failure, indicating something that is not really an error. For example that a mailer could not create a connection, and the request should be reattempted later.</dd> 
<dt><b>EX_PROTOCOL</b></dt> 
<dd>The remote system returned something that was &quot;not possible&quot; during a protocol exchange.</dd> 
<dt><b>EX_OSFILE</b></dt> 
<dd>You did not have sufficient permission to perform the operation. This is not intended for file system problems, which should use <b>EX_NOINPUT</b> or <b>EX_CANTCREAT</b>, but rather for higher level permissions.</dd> 
<dt><b>EX_CONFIG</b></dt> 
<dd>Something was found in an unconfigured or misconfigured state.</dd>
</dl>
<p>The numerical values corresponding to the symbolical ones are given in parenthesis for easy reference.</p> <h2>STANDARDS</h2>
<p>BSD.</p> <h2>HISTORY</h2>
<p>The <i>&lt;sysexits.h&gt;</i> file appeared in 4.0BSD for use by the deliverymail utility, later renamed to <b>sendmail</b>(8).</p> <h2>CAVEATS</h2>
<p>The choice of an appropriate exit value is often ambiguous.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-err/">err</a></b>(3), <b><a href="/docs/linux/man/3-error/">error</a></b>(3), <b><a href="/docs/linux/man/3-exit/">exit</a></b>(3)</p>
