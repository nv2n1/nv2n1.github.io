---
title: "llapi_unlink_foreign(3)"
name: "llapi_unlink_foreign"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_unlink_foreign/"
description: "llapi_unlink_foreign – unlink file/dir with foreign layout on a Lustre filesystem"
---

<p>llapi_unlink_foreign – unlink file/dir with foreign layout on a Lustre filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_unlink_foreign(char *name);</code></pre><h2>DESCRIPTION</h2>
<p><b>llapi_unlink_foreign()</b> will allow to unlink a file/dir of <i>name</i> with foreign LOV/LMV, that would be prevented to be using regular unlink/rmdir command/syscall. It also works for regular file/dir.</p> <h2>RETURN VALUES</h2>
<p><b>llapi_unlink_foreign()</b> return:</p>
<dl> 
<dt>=0</dt> 
<dd>on success.</dd> 
<dt>&lt;0</dt> 
<dd>on failure, the absolute value is an error code.</dd>
</dl> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOENT</b></dt> 
<dd><i>name</i> does not exist.</dd> 
<dt><b>ENOTTY</b></dt> 
<dd><i>name</i> may not point to a Lustre filesystem.</dd>
</dl> <h2>EXAMPLES</h2>
<pre>#include &lt;stdlib.h&gt;
#include &lt;unistd.h&gt;
#include &lt;stdio.h&gt;
#include &lt;lustre/lustreapi.h&gt;
int main(int argc, char **argv)
{
	char *foreign = NULL;
	int c, rc;
	while ((c = getopt(argc, argv, &quot;hf:&quot;)) != -1) {
		switch (c) {
		case 'f':
			foreign = optarg;
			break;
		case 'h':
		default:
			fprintf(stderr,
				&quot;Usage: %s [-f &lt;foreign file/dir pathname&gt;]0,
				argv[0]);
			exit(0);
			break;
		}
	}
	if (foreign == NULL) {
		fprintf(stderr, &quot;a foreign file/dir pathname must be provided0);
		exit(0);
	}
	rc = llapi_unlink_foreign(foreign);
	if (rc &lt; 0)
		fprintf(stderr, &quot;llapi_unlink_foreign() error: %d0, rc);
	return rc;
}</pre> <h2>AVAILABILITY</h2>
<p><b>llapi_unlink_foreign()</b> is part of the <b>lustre</b>(7) user application interface library since release 2.9.0</p> <h2>SEE ALSO</h2>
<p><b>lustre</b>(7), <b>lustreapi</b>(7)</p>
