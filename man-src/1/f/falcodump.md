---
title: "falcodump(1)"
name: "falcodump"
section: "1"
letter: "f"
url: "/docs/linux/man/1-falcodump/"
description: "falcodump – Dump log data to a file using a Falco source plugin."
---

<p>falcodump – Dump log data to a file using a Falco source plugin.</p> <h2>SYNOPSIS</h2>
<p>Common options falcodump [ --help ] [ --version ] [ --plugin-api-version ] [ --extcap-interfaces ] [ --extcap-dlts ] [ --extcap-interface=&lt;interface&gt; ] [ --extcap-config ] [ --extcap-capture-filter=&lt;capture filter&gt; ] [ --capture ] [ --fifo=&lt;path to file or pipe&gt; ] [ --plugin-source=&lt;source path or URL&gt; ] [ --log-level=&lt;log level&gt; ] [ --log-file=&lt;path to file&gt; ]</p><p>System call options [ --include-capture-processes=&lt;TRUE or FALSE&gt; ] [ --include-switch-calls=&lt;TRUE or FALSE&gt; ]</p><p>CloudTrail plugin options [ --cloudtrail-s3downloadconcurrency=&lt;number of concurrent downloads&gt; ] [ --cloudtrail-s3interval=&lt;timeframe&gt; ] [ --cloudtrail-s3accountlist=&lt;comma separated account IDs&gt; ] [ --cloudtrail-sqsdelete=&lt;true or false&gt; ] [ --cloudtrail-useasync=&lt;true or false&gt; ] [ --cloudtrail-uses3sns=&lt;true or false&gt; ] [ --cloudtrail-aws-region=&lt;AWS region&gt; ] [ --cloudtrail-aws-profile=&lt;AWS profile&gt; ] [ --cloudtrail-aws-config=&lt;path&gt; ] [ --cloudtrail-aws-credentials=&lt;path to file&gt; ]</p><h2>DESCRIPTION</h2>
<p><b>falcodump</b> is an extcap tool that allows one to capture log messages from cloud providers.</p>
<p>Each plugin is listed as a separate interface. For example, the AWS CloudTrail plugin is listed as “cloudtrail”.</p> <h2>OPTIONS</h2>
<p>--help</p>
<p>Print program arguments. This will also list the configuration arguments for each plugin.</p>
<p>--version</p>
<p>Print the program version.</p>
<p>--plugin-api-version</p>
<p>Print the Falco plugin API version.</p>
<p>--extcap-interfaces</p>
<p>List the available interfaces.</p>
<p>--extcap-interface=&lt;interface&gt;</p>
<p>Use the specified interface.</p>
<p>--extcap-dlts</p>
<p>List the DLTs of the specified interface.</p>
<p>--extcap-config</p>
<p>List the configuration options of specified interface.</p>
<p>--extcap-capture-filter=&lt;capture filter&gt;</p>
<p>The capture filter. Must be a valid Sysdig / Falco filter.</p>
<p>--capture</p>
<p>Start capturing from the source specified by --plugin-source via the specified interface and write raw packet data to the location specified by --fifo.</p>
<p>--fifo=&lt;path to file or pipe&gt;</p>
<p>Save captured packet to file or send it through pipe.</p>
<p>--plugin-source=&lt;source path or URL&gt;</p>
<p>Capture from the specified location.</p>
<p>--log-level</p>
<p>Set the log level</p>
<p>--log-file</p>
<p>Set a log file to log messages in addition to the console</p> <h2>SYSTEM CALL OPTIONS</h2>
<p>--include-capture-processes</p>
<p>Include system calls for capture processes (falcodump, dumpcap, and Stratoshark) if TRUE. Defaults to FALSE.</p>
<p>--include-switch-calls</p>
<p>Include &quot;switch&quot; calls if TRUE. Defaults to FALSE.</p> <h2>PLUGINS</h2> <h3>cloudtrail (AWS CloudTrail)</h3>
<p>--cloudtrail-s3downloadconcurrency</p>
<p>Controls the number of background goroutines used to download S3 files (Default: 32)</p>
<p>--cloudtrail-s3interval</p>
<p>Download log files over the specified interval (Default: no interval)</p>
<p>--cloudtrail-s3accountlist</p>
<p>If source is an organization CloudTrail S3 bucket download log files for all specified account IDs (Default: no account IDs)</p>
<p>--cloudtrail-sqsdelete</p>
<p>If true then the plugin will delete SQS messages from the queue immediately after receiving them (Default: true)</p>
<p>--cloudtrail-useasync</p>
<p>If true then async extraction optimization is enabled (Default: true)</p>
<p>--cloudtrail-uses3sns</p>
<p>If true then the plugin will expect SNS messages to originate from S3 instead of directly from Cloudtrail (Default: false)</p>
<p>--cloudtrail-aws-profile</p>
<p>If non-empty overrides the AWS shared configuration profile (e.g. 'default') and environment variables such as AWS_PROFILE (Default: empty)</p>
<p>--cloudtrail-aws-region</p>
<p>If non-empty overrides the AWS region specified in the profile (e.g. 'us-east-1') and environment variables such as AWS_REGION (Default: empty)</p>
<p>--cloudtrail-aws-config</p>
<p>If non-empty overrides the AWS shared configuration filepath (e.g. ~/.aws/config) and env variables such as AWS_CONFIG_FILE (Default: empty)</p>
<p>--cloudtrail-aws-credentials</p>
<p>If non-empty overrides the AWS shared credentials filepath (e.g. ~/.aws/credentials) and env variables such as AWS_SHARED_CREDENTIALS_FILE (Default: empty)</p>
<p>CloudTrail sources can be S3 buckets or SQS queue URLs. S3 bucket URLs have the form</p>
<p>'s3://<i>bucket_name</i>/<i>prefix</i>/AWSLogs/<i>account-id</i>/CloudTrail/<i>region</i>/<i>year</i>/<i>month</i>/<i>day</i>'</p>
<p>For organization CloudTrail the S3 bucket URL can be</p>
<p>'s3://<i>bucket_name</i>/<i>prefix</i>/AWSLogs/<i>org-id</i>/<i>account-id</i>/CloudTrail/<i>region</i>/<i>year</i>/<i>month</i>/<i>day</i>'</p>
<p>The <i>region</i>, <i>year</i>, <i>month</i>, and <i>day</i> components can be omitted in order to fetch more or less data. For example, the source 's3://mybucket/AWSLogs/012345678/CloudTrail/us-west-2/2023' will fetch all CloudWatch logs for the year 2023.</p>
<p>If the URL ends with '<i>account-id</i>/' or '<i>account-id</i>/CloudTrail/' (for example 's3://mybucket/AWSLOGS/012345678912/') the option '--cloudtrail-s3interval' can be used to define the time frame. A s3interval of '1d' for example would get all events of the last 24 hours from all available regions. A s3interval of '2w-1w' would get all events from all regions from two weeks ago up to one week ago. The s3invterval can also be defined as a RFC 3339-style timestamp like '2024-02-29T18:07:17Z' or '2024-02-29T00:00:00Z-2024-03-01T23:59:59Z'.</p>
<p>If the URL ends with 'AWSLogs/<i>org-id</i>' option '--cloudtrail-s3accountlist' can be used to specify account IDs. This can be combined with '--cloudtrail-s3interval'. A source like 's3://my-org-bucket/AWSLogs/o-123abc/' with '--cloudstrail-s3accountlist' set to '123456789012,987654321098' and '--cloudtrail-s3interval' set to '30m' would get all events of the last 30min from all regions for accounts 123456789012 and 987654321098.</p>
<p>If source URL is the organization CloudTrail bucket (like 's3://my-org-bucket/AWSLogs/o-123abc') and '--s3accountlist' is not set the plugin iterates over all accounts (limited by '--s3interval' if set). Attention: Depending on the size of the organization and the time interval, this can take a long time.</p>
<p>The cloudtrail plugin uses the AWS SDK for Go, which can obtain profile, region, and credential settings from a set of standard <i>environment variables and configuration files</i> &lt;https://aws.github.io/aws-sdk-go-v2/docs/configuring-sdk/&gt;. Falcodump will show a list of locally configured profiles and the current regions, and will let you supply a custom value as well.</p>
<p>More information is available in the <i>README</i> &lt;https://github.com/falcosecurity/plugins/blob/master/plugins/cloudtrail/README.md&gt; of the CloudTrail plugin.</p> <h2>EXAMPLES</h2>
<p>To see program arguments:</p>
 <pre>falcodump --help</pre> <p>To see program version:</p>
 <pre>falcodump --version</pre> <p>To see interfaces:</p>
 <pre>falcodump --extcap-interfaces</pre> <p>Only one interface (falcodump) is supported.</p>
<p><b>Example output</b></p>
 <pre>interface {value=cloudtrail}{display=Falco plugin}</pre> <p>To see interface DLTs:</p>
 <pre>falcodump --extcap-interface=cloudtrail --extcap-dlts</pre> <p><b>Example output</b></p>
 <pre>dlt {number=147}{name=cloudtrail}{display=USER0}</pre> <p>To see interface configuration options:</p>
 <pre>falcodump --extcap-interface=cloudtrail --extcap-config</pre> <p><b>Example output</b></p>
 <pre>arg {number=0}{call=--plugin-source}{display=Plugin source}{type=string}{tooltip=The plugin data source. This us usually a URL.}{placeholder=Enter a source URL…}{required=true}{group=Capture}
arg {number=1}{call=cloudtrail-s3downloadconcurrency}{display=s3DownloadConcurrency}{type=integer}{default=1}{tooltip=Controls the number of background goroutines used to download S3 files (Default: 1)}{group=Capture}
arg {number=2}{call=cloudtrail-sqsdelete}{display=sqsDelete}{type=boolean}{default=true}{tooltip=If true then the plugin will delete sqs messages from the queue immediately after receiving them (Default: true)}{group=Capture}
arg {number=3}{call=cloudtrail-useasync}{display=useAsync}{type=boolean}{default=true}{tooltip=If true then async extraction optimization is enabled (Default: true)}{group=Capture}</pre> <p>To capture AWS CloudTrail events from an S3 bucket:</p>
 <pre>falcodump --extcap-interface=cloudtrail --fifo=/tmp/cloudtrail.pcap --plugin-source=s3://aws-cloudtrail-logs.../CloudTrail/us-east-2/... --capture</pre> <p>or:</p>
 <pre>falcodump --capture --extcap-interface cloudtrail --fifo ~/cloudtrail.pcap --plugin-source s3://my-cloudtrail-bucket/AWSLogs/o-abc12345/123456789012/ --cloudtrail-s3downloadconcurrency 32 --cloudtrail-s3interval 5d-2d --cloudtrail-aws-region eu-west-1</pre> 
<p><br/>
<b>Note</b></p><p>CTRL + C should be used to stop the capture in order to ensure clean termination.</p>
 <h2>SEE ALSO</h2>
<p>stratoshark(1), strato(1), <a href="/docs/linux/man/1-dumpcap/">dumpcap</a>(1), extcap(4)</p> <h2>NOTES</h2>
<p><b>falcodump</b> is part of the <b>Stratoshark</b> distribution. The latest version of <b>Stratoshark</b> can be found at <i></i> &lt;https://www.wireshark.org&gt;.</p>
<p>HTML versions of the Wireshark project man pages are available at <i></i> &lt;https://www.wireshark.org/docs/man-pages&gt;.</p> <h2>AUTHORS</h2>
<p><b>Original Author</b> <br/> Gerald Combs &lt;gerald[AT]wireshark.org&gt;</p>
