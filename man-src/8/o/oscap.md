---
title: "oscap(8)"
name: "oscap"
section: "8"
letter: "o"
url: "/docs/linux/man/8-oscap/"
description: "oscap – OpenSCAP command line tool"
---

<p>oscap – OpenSCAP command line tool</p>
 <h2>SYNOPSIS</h2>
<pre><code>oscap [general-options] module operation [operation-options-and-arguments]</code></pre><h2>DESCRIPTION</h2>
<p><b>oscap</b> is Security Content Automation Protocol (SCAP) toolkit based on OpenSCAP library. It provides various functions for different SCAP specifications (modules).</p>
<p>OpenSCAP tool claims to provide capabilities of Authenticated Configuration Scanner and Authenticated Vulnerability Scanner as defined by The National Institute of Standards and Technology.</p>
 <h2>GENERAL OPTIONS</h2>
<dl> 
<dt><b>-V, --version</b></dt> 
<dd>Print supported SCAP specifications, location of schema files, schematron files, CPE files, probes and supported OVAL objects. Displays a list of inbuilt CPE names.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Help screen.  </dd>
</dl> <h2>MODULES</h2>
<dl> 
<dt><b>info</b></dt> 
<dd>Determine type and print information about a file.</dd> 
<dt><b>xccdf</b></dt> 
<dd>The eXtensible Configuration Checklist Description Format.</dd> 
<dt><b>oval</b></dt> 
<dd>Open Vulnerability and Assessment Language.</dd> 
<dt><b>ds</b></dt> 
<dd>SCAP Data Stream</dd> 
<dt><b>cpe</b></dt> 
<dd>Common Platform Enumeration.  </dd>
</dl> <h2>COMMON OPTIONS FOR ALL MODULES</h2>
<dl> 
<dt><b>--verbose VERBOSITY_LEVEL</b></dt> 

</dl>
<p>Turn on verbose mode at specified verbosity level. VERBOSITY_LEVEL is one of: DEVEL, INFO, WARNING, ERROR.</p>
<dl> 
<dt><b>--verbose-log-file FILE</b></dt> 

</dl>
<p>Set filename to write additional information.</p>
 <h2>INFO OPERATIONS</h2>
<dl> 
<dt>[<i>options</i>] any-scap-file.xml</dt> 

</dl>
<p>This module prints information about SCAP content in a file specified on a command line. It determines SCAP content type, specification version, date of creation, date of import and so on. Info module doesn't require any additional operation switch.</p><p>For XCCDF or SCAP source data stream files, the info module prints out IDs of incorporated profiles, components, and data streams. These IDs can be used to specify the target for evaluation. Use options --profile, --xccdf-id (or --oval-id), and --datastream-id respectively.</p>
<p><b>--fetch-remote-resources</b></p>
<p>Allow download of remote components referenced from data stream.</p>
<dl> 
<dt><b>--list-rules</b></dt> 

</dl>
<p>Print IDs of XCCDF rules that are selected by the given profile, one per line. This option must be used together with <b>--profile</b>. The output is machine-readable and contains only rule IDs with no additional decoration.</p>
<dl> 
<dt><b>--list-vars</b></dt> 

</dl>
<p>Print XCCDF Value IDs and their resolved values for the given profile, one per line, tab-separated. This option must be used together with <b>--profile</b>. The output is machine-readable.</p>
<dl> 
<dt><b>--local-files DIRECTORY</b></dt> 

</dl>
<p>Instead of downloading remote data stream components from the network, use data stream components stored locally as files in the given directory. In place of the remote data stream component OpenSCAP will attempt to use a file whose file name is equal to @name attribute of the uri element within the catalog element within the component-ref element in the data stream if such file exists. This option works only with SCAP 1.3 source data streams. It can't be used with SCAP 1.2 source data streams.</p>
<dl> 
<dt><b>--profile PROFILE</b></dt> 

</dl>
<p>Show info of the profile with the given ID.</p>
<dl> 
<dt><b>--profiles</b></dt> 

</dl>
<p>Show profiles from the input file in the &lt;id&gt;:&lt;title&gt; format, one line per profile.</p>
<dl> 
<dt><b>--references</b></dt> 

</dl>
<p>Show list of references available in each benchmark.</p>
 <h2>XCCDF OPERATIONS</h2>
<dl> 
<dt><b><b>eval</b> [<i>options</i>] INPUT_FILE [<i>oval-definitions-files</i>]</b></dt> 

</dl>
<p>Perform evaluation of XCCDF document file given as INPUT_FILE. Print result of each rule to standard output, including rule title, rule id and security identifier(CCE). Optionally you can give an SCAP source data stream as the INPUT_FILE instead of an XCCDF file (see --datastream-id).</p><p>oscap returns 0 if all rules pass. If there is an error during evaluation, the return code is 1. If there is at least one rule with either fail or unknown result, oscap finishes with return code 2.</p>
<p>Unless --skip-validation is used, the INPUT_FILE is validated using XSD schemas (depending on document type of INPUT_FILE) and rejected if invalid.</p>
<p>You may specify OVAL Definition files as the last parameter, XCCDF evaluation will then proceed only with those specified files. Otherwise, when <i>oval-definitions-files</i> parameter is missing, oscap tool will try to load all OVAL Definition files referenced from XCCDF automatically (search in the same path as XCCDF).</p>
<dl> 
<dt><b>--profile PROFILE</b></dt> 

</dl>
<p>Select a particular profile from XCCDF document. If &quot;(all)&quot; is given a virtual profile that selects all groups and rules will be used.</p>
<dl> 
<dt><b>--rule RULE</b></dt> 

</dl>
<p>Select a particular rule from XCCDF document. Only this rule will be evaluated. Any other rules required by this rule won't be evaluated. Rule will use values according to the selected profile. If no profile is selected, default values are used. This option can be used multiple times to specify multiple rules at once.</p>
<dl> 
<dt><b>--skip-rule RULE</b></dt> 

</dl>
<p>Skip a particular rule from XCCDF document. This option can be used multiple times to skip multiple rules at once.</p>
<dl> 
<dt><b>--reference NAME:IDENTIFIER</b></dt> 

</dl>
<p>Evaluate rules matching the given reference. This option can be used to check for evaluating compliance with a particular policy requirement. Rules that match the reference will be evaluated, other rules will be skipped and a result of notselected will be returned. The argument needs to be provided in the form NAME:IDENTIFIER (colon is a separator), where NAME is the reference name used as a text of xccdf:reference elements that are child of xccdf:Benchmark element and IDENTIFIER is a text of xccdf:reference element that is child of a particular xccdf:Rule element which has the same @href value as the xccdf:reference element of the NAME value. This feature requires SCAP content to be formed in the aforementioned way. For example: --reference &quot;cis:4.1.3.19&quot;, --reference &quot;anssi:BP28(R29)&quot; List of references available in the given benchmark can be obtained by running the oscap info --references command.</p>
<dl> 
<dt><b>--tailoring-file TAILORING_FILE</b></dt> 

</dl>
<p>Use given file for XCCDF tailoring. Select profile from tailoring file to apply using --profile. If both --tailoring-file and --tailoring-id are specified, --tailoring-file takes priority.</p>
<dl> 
<dt><b>--tailoring-id COMPONENT_REF_ID</b></dt> 

</dl>
<p>Use tailoring component in input source data stream for XCCDF tailoring. The tailoring component must be specified by its Ref-ID (value of component-ref/@id attribute in input source data stream). Select profile from tailoring component to apply using --profile. If both --tailoring-file and --tailoring-id are specified, --tailoring-file takes priority.</p>
<dl> 
<dt><b>--cpe CPE_FILE</b></dt> 

</dl>
<p>Use given CPE dictionary or language (auto-detected) for applicability checks. (Some CPE names are provided by openscap, see oscap --version for inbuilt CPE names)</p>
<dl> 
<dt><b>--results FILE</b></dt> 

</dl>
<p>Write XCCDF results into FILE.</p>
<dl> 
<dt><b>--results-arf FILE</b></dt> 

</dl>
<p>Writes results to a given FILE in Asset Reporting Format. It is recommended to use this option instead of --results when dealing with data streams.</p>
<dl> 
<dt><b>--stig-viewer FILE</b></dt> 

</dl>
<p>Writes XCCDF results into FILE. The rule result IDs in FILE are modified according to STIG references in evaluated content. The FILE can be simply imported into DISA STIG Viewer. See <i>https://public.cyber.mil/stigs/srg-stig-tools/</i> for information about DISA STIG Viewer.</p>
<dl> 
<dt><b>--thin-results</b></dt> 

</dl>
<p>Thin Results provides only minimal amount of information in OVAL/ARF results. The option --without-syschar is automatically enabled when you use Thin Results.</p>
<dl> 
<dt><b>--without-syschar</b></dt> 

</dl>
<p>Don't provide system characteristics in OVAL/ARF result files.</p>
<dl> 
<dt><b>--report FILE</b></dt> 

</dl>
<p>Write HTML report into FILE.</p>
<dl> 
<dt><b>--oval-results</b></dt> 

</dl>
<p>Generate OVAL Result file for each OVAL session used for evaluation. File with name '<i>original-oval-definitions-filename</i>.result.xml' will be generated for each referenced OVAL file in current working directory. To change the directory where OVAL files are generated change the CWD using the `cd` command.</p>
<dl> 
<dt><b>--check-engine-results</b></dt> 

</dl>
<p>After evaluation is finished, each loaded check engine plugin is asked to export its results. The export itself is plugin specific, please refer to documentation of the plugin for more details.</p>
<dl> 
<dt><b>--export-variables</b></dt> 

</dl>
<p>Generate OVAL Variables documents which contain external variables' values that were provided to the OVAL checking engine during evaluation. The filename format is '<i>original-oval-definitions-filename</i>-<i>session-index</i>.variables-<i>variables-index</i>.xml'.</p>
<dl> 
<dt><b>--datastream-id ID</b></dt> 

</dl>
<p>Uses a data stream with that particular ID from the given data stream collection. If not given the first data stream is used. Only applies if you give source data stream in place of an XCCDF file.</p>
<dl> 
<dt><b>--xccdf-id ID</b></dt> 

</dl>
<p>Takes component ref with given ID from checklists. This allows one to select a particular XCCDF component even in cases where there are multiple XCCDFs in a single data stream. If none is given, the first component from the checklists element is used.</p>
<dl> 
<dt><b>--benchmark-id ID</b></dt> 

</dl>
<p>Selects a component ref from any data stream that references a component with XCCDF Benchmark such that its @id attribute matches given string exactly. Please note that this is not the recommended way of selecting a component-ref. You are advised to use --xccdf-id AND/OR --datastream-id for more precision. --benchmark-id is only used when both --xccdf-id and --datastream-id are not present on the command line!</p>
<dl> 
<dt><b>--skip-validation</b></dt> 

</dl>
<p>Do not validate input/output files.</p>
<dl> 
<dt><b>--skip-signature-validation</b></dt> 

</dl>
<p>Do not validate digital signatures in digitally signed SCAP source data streams.</p>
<dl> 
<dt><b>--enforce-signature</b></dt> 

</dl>
<p>Process only digitally signed SCAP source data streams. Data streams without a signature would be rejected if this switch is used.</p>
<dl> 
<dt><b>--fetch-remote-resources</b></dt> 

</dl>
<p>Allow download of remote OVAL content referenced from XCCDF by check-content-ref/@href.</p>
<dl> 
<dt><b>--local-files DIRECTORY</b></dt> 

</dl>
<p>Instead of downloading remote data stream components from the network, use data stream components stored locally as files in the given directory. In place of the remote data stream component OpenSCAP will attempt to use a file whose file name is equal to @name attribute of the uri element within the catalog element within the component-ref element in the data stream if such file exists. This option works only with SCAP 1.3 source data streams. It can't be used with SCAP 1.2 source data streams.</p>
<dl> 
<dt><b>--remediate</b></dt> 

</dl>
<p>Execute XCCDF remediation in the process of XCCDF evaluation. This option automatically executes content of XCCDF fix elements for failed rules, and thus this shall be avoided unless for trusted content. Use of this option is always at your own risk.</p>
<dl> 
<dt><b>--show-rule-details</b></dt> 

</dl>
<p>Show rule description and rationale when reporting results.</p> <dl> 
<dt><b>remediate [<i>options</i>] INPUT_FILE [<i>oval-definitions-files</i>]</b></dt> 

</dl>
<p>This module provides post-scan remediation. It assumes that the INPUT_FILE is result of `oscap xccdf eval` operation. The input file must contain TestResult element. This module executes XCCDF fix elements for failed rule-result contained in the given TestResult. Use of this option is always at your own risk and it shall be avoided unless for trusted content.</p><dl> 
<dt><b>--result-id ID</b></dt> 

</dl>
<p>ID of the XCCDF TestResult element which shall be remedied. If this option is missing the last TestResult (in top-down processing) will be remedied.</p>
<dl> 
<dt><b>--skip-validation</b></dt> 

</dl>
<p>Do not validate input/output files.</p>
<dl> 
<dt><b>--fetch-remote-resources</b></dt> 

</dl>
<p>Allow download of remote OVAL content referenced from XCCDF by check-content-ref/@href.</p>
<dl> 
<dt><b>--local-files DIRECTORY</b></dt> 

</dl>
<p>Instead of downloading remote data stream components from the network, use data stream components stored locally as files in the given directory. In place of the remote data stream component OpenSCAP will attempt to use a file whose file name is equal to @name attribute of the uri element within the catalog element within the component-ref element in the data stream if such file exists. This option works only with SCAP 1.3 source data streams. It can't be used with SCAP 1.2 source data streams.</p>
<dl> 
<dt><b>--cpe CPE_FILE</b></dt> 

</dl>
<p>Use given CPE dictionary or language (auto-detected) for applicability checks.</p>
<dl> 
<dt><b>--results FILE</b></dt> 

</dl>
<p>Write XCCDF results into FILE.</p>
<dl> 
<dt><b>--results-arf FILE</b></dt> 

</dl>
<p>Writes results to a given FILE in Asset Reporting Format. It is recommended to use this option instead of --results when dealing with data streams.</p>
<dl> 
<dt><b>--stig-viewer FILE</b></dt> 

</dl>
<p>Writes XCCDF results into FILE. The rule result IDs in FILE are modified according to STIG references in evaluated content. The FILE can be simply imported into DISA STIG Viewer. See <i>https://public.cyber.mil/stigs/srg-stig-tools/</i> for information about DISA STIG Viewer.</p>
<dl> 
<dt><b>--report FILE</b></dt> 

</dl>
<p>Write HTML report into FILE.</p>
<dl> 
<dt><b>--oval-results</b></dt> 

</dl>
<p>Generate OVAL Result file for each OVAL session used for evaluation. File with name '<i>original-oval-definitions-filename</i>.result.xml' will be generated for each referenced OVAL file.</p>
<dl> 
<dt><b>--check-engine-results</b></dt> 

</dl>
<p>After evaluation is finished, each loaded check engine plugin is asked to export its results. The export itself is plugin specific, please refer to documentation of the plugin for more details.</p>
<dl> 
<dt><b>--export-variables</b></dt> 

</dl>
<p>Generate OVAL Variables documents which contain external variables' values that were provided to the OVAL checking engine during evaluation. The filename format is '<i>original-oval-definitions-filename</i>-<i>session-index</i>.variables-<i>variables-index</i>.xml'.</p>
<dl> 
<dt><b>--progress</b></dt> 

</dl>
<p>Switch to sparse output suitable for progress reporting. Format of the output is &quot;$rule_id:$result\n&quot;.</p>
<dl> 
<dt><b>--progress-full</b></dt> 

</dl>
<p>Switch to sparse but a bit more saturated output also suitable for progress reporting. Format of the output is &quot;$rule_id|$rule_title|$result\n&quot;.</p> <dl> 
<dt><b>resolve -o output-file xccdf-file</b></dt> 

</dl>
<p>Resolve an XCCDF file as described in the XCCDF specification. It will flatten inheritance hierarchy of XCCDF profiles, groups, rules, and values. Result is another XCCDF document, which will be written to <i>output-file</i>.</p><dl> 
<dt><b>--force</b></dt> 
<dd>Force resolving XCCDF document even if it is already marked as resolved.</dd>
</dl> <dl> 
<dt><b>validate [<i>options</i>] xccdf-file</b></dt> 

</dl>
<p>Validate given XCCDF file against a XML schema. Every found error is printed to the standard error. Return code is 0 if validation succeeds, 1 if validation could not be performed due to some error, 2 if the XCCDF document is not valid.</p><dl> 
<dt><b>--skip-schematron</b></dt> 
<dd>Turn off Schematron-based validation. It is able to find more errors and inconsistencies but is much slower. Schematron is available only for XCCDF version 1.2.</dd>
</dl> <dl> 
<dt><b>export-oval-variables [<i>options</i>] xccdf-file [<i>oval-definitions-files</i>]</b></dt> 

</dl>
<p>Collect all the XCCDF values that would be used by OVAL during evaluation of a certain profile and export them as OVAL external-variables document(s). The filename format is '<i>original-oval-definitions-filename</i>-<i>session-index</i>.variables-<i>variables-index</i>.xml'.</p><dl> 
<dt><b>--profile PROFILE</b></dt> 

</dl>
<p>Select a particular profile from XCCDF document.</p>
<dl> 
<dt><b>--fetch-remote-resources</b></dt> 

</dl>
<p>Allow download of remote OVAL content referenced from XCCDF by check-content-ref/@href.</p>
<dl> 
<dt><b>--local-files DIRECTORY</b></dt> 

</dl>
<p>Instead of downloading remote data stream components from the network, use data stream components stored locally as files in the given directory. In place of the remote data stream component OpenSCAP will attempt to use a file whose file name is equal to @name attribute of the uri element within the catalog element within the component-ref element in the data stream if such file exists. This option works only with SCAP 1.3 source data streams. It can't be used with SCAP 1.2 source data streams.</p>
<dl> 
<dt><b>--skip-validation</b></dt> 

</dl>
<p>Do not validate input/output files.</p>
<dl> 
<dt><b>--datastream-id ID</b></dt> 

</dl>
<p>Uses a data stream with that particular ID from the given data stream collection. If not given the first data stream is used. Only applies if you give an SCAP source data stream in place of an XCCDF file.</p>
<dl> 
<dt><b>--xccdf-id ID</b></dt> 

</dl>
<p>Takes component ref with given ID from checklists. This allows one to select a particular XCCDF component even in cases where there are 2 XCCDFs in one data stream.</p>
<dl> 
<dt><b>--benchmark-id ID</b></dt> 

</dl>
<p>Selects a component ref from any data stream that references a component with XCCDF Benchmark such that its @id attribute matches given string exactly. Please note that this is not the recommended way of selecting a component-ref. You are advised to use --xccdf-id AND/OR --datastream-id for more precision. --benchmark-id is only used when both --xccdf-id and --datastream-id are not present on the command line!</p>
<dl> 
<dt><b>--cpe CPE_FILE</b></dt> 

</dl>
<p>Use given CPE dictionary or language (auto-detected) for applicability checks. The variables documents are created only for xccdf:Rules which are applicable.</p> <dl> 
<dt><b><b>generate</b> [<i>options</i>] &lt;submodule&gt; [submodule-specific-options]</b></dt> 

</dl>
<p>Generate another document from an XCCDF file such as security guide or result report.</p><dl> 
<dt><b>--profile ID</b></dt> 
<dd>Apply profile with given ID to the Benchmark before further processing takes place.</dd> 
<dt>Available submodules:</dt> 
 
<dt><b><b>guide</b> [<i>options</i>] xccdf-file</b></dt> 

</dl>
<p>Generate a HTML document containing a security guide from an XCCDF Benchmark. Unless the --output option is specified it will be written to the standard output. Without profile being set only groups (not rules) will be included in the output.</p><dl> 
<dt><b>--output FILE</b></dt> 
<dd>Write the guide to this file instead of standard output.</dd> 
<dt><b>--hide-profile-info</b></dt> 
<dd>This option has no effect and is kept only for backward compatibility purposes.</dd> 
<dt><b>--benchmark-id ID</b></dt> 
<dd>Selects a component ref from any datastream that references a component with XCCDF Benchmark such that its @id attribute matches given string exactly.</dd> 
<dt><b>--xccdf-id ID</b></dt> 
<dd>Takes component ref with given ID from checklists. This allows one to select a particular XCCDF component even in cases where there are multiple XCCDFs in a single data stream. If none is given, the first component from the checklists element is used.</dd> 
<dt><b>--tailoring-file TAILORING_FILE</b></dt> 
<dd>Use given file for XCCDF tailoring. Select profile from tailoring file to apply using --profile. If both --tailoring-file and --tailoring-id are specified, --tailoring-file takes priority.</dd> 
<dt><b>--tailoring-id COMPONENT_REF_ID</b></dt> 
<dd>Use tailoring component in input source data stream for XCCDF tailoring. The tailoring component must be specified by its Ref-ID (value of component-ref/@id attribute in input source data stream). Select profile from tailoring component to apply using --profile. If both --tailoring-file and --tailoring-id are specified, --tailoring-file takes priority.</dd> 
<dt><b>--skip-signature-validation</b></dt> 
<dd>Do not validate digital signatures in digitally signed SCAP source data streams.</dd> 
<dt><b>--enforce-signature</b></dt> 
<dd>Process only digitally signed SCAP source data streams. Data streams without a signature would be rejected if this switch is used.</dd>
</dl> <dl> 
<dt><b><b>report</b> [<i>options</i>] xccdf-file</b></dt> 

</dl>
<p>Generate a HTML document containing results of an XCCDF Benchmark execution. Unless the --output option is specified it will be written to the standard output.</p><dl> 
<dt><b>--output FILE</b></dt> 
<dd>Write the report to this file instead of standard output.</dd> 
<dt><b>--result-id ID</b></dt> 
<dd>ID of the XCCDF TestResult from which the report will be generated.</dd>
</dl> <dl> 
<dt><b><b>fix</b> [<i>options</i>] xccdf-file</b></dt> 

</dl>
<p>Generate a script that shall bring the system to a state of compliance with given XCCDF Benchmark. There are 2 possibilities when generating fixes: Result-oriented fixes (--result-id) or Profile-oriented fixes (--profile). Result-oriented takes precedences over Profile-oriented, if result-id is given, oscap will ignore any profile provided.</p><dl> 
<dt>Result-oriented fixes are generated using result-id provided to select only the failing rules from results in xccdf-file, it skips all other rules.</dt> 
<dd>It isn't possible to generate result-oriented fixes for the kickstart and bootc fix type.</dd> 
<dt>Profile-oriented fixes are generated using all rules within the provided profile. If no result-id/profile are provided, (default) profile will be used to generate fixes.</dt> 
 
<dt><b>--fix-type TYPE</b></dt> 
<dd>Specify fix type. There are multiple programming languages in which the fix script can be generated. TYPE should be one of: bash, ansible, puppet, anaconda, ignition, kubernetes, blueprint, kickstart, bootc. Default is bash.</dd> 
<dt><b>--output FILE</b></dt> 
<dd>Write the report to this file instead of standard output.</dd> 
<dt><b>--result-id </b><i>ID</i></dt> 
<dd>Fixes will be generated for failed rule-results of the specified TestResult.</dd> 
<dt><b>--xccdf-id ID</b></dt> 
<dd>Takes component ref with given ID from checklists. This allows one to select a particular XCCDF component even in cases where there are multiple XCCDFs in a single data stream. If none is given, the first component from the checklists element is used.</dd> 
<dt><b>--benchmark-id ID</b></dt> 
<dd>Selects a component ref from any data stream that references a component with XCCDF Benchmark such that its @id attribute matches given string exactly.</dd> 
<dt><b>--tailoring-file TAILORING_FILE</b></dt> 
<dd>Use given file for XCCDF tailoring. Select profile from tailoring file to apply using --profile. If both --tailoring-file and --tailoring-id are specified, --tailoring-file takes priority.</dd> 
<dt><b>--tailoring-id COMPONENT_REF_ID</b></dt> 
<dd>Use tailoring component in input source data stream for XCCDF tailoring. The tailoring component must be specified by its Ref-ID (value of component-ref/@id attribute in input source data stream). Select profile from tailoring component to apply using --profile. If both --tailoring-file and --tailoring-id are specified, --tailoring-file takes priority.</dd> 
<dt><b>--skip-signature-validation</b></dt> 
<dd>Do not validate digital signatures in digitally signed SCAP source data streams.</dd> 
<dt><b>--enforce-signature</b></dt> 
<dd>Process only digitally signed SCAP source data streams. Data streams without a signature would be rejected if this switch is used.</dd>
</dl> <dl> 
<dt><b><b>custom</b> --stylesheet xslt-file [<i>options</i>] xccdf-file</b></dt> 

</dl>
<p>Generate a custom output (depending on given XSLT file) from an XCCDF file.</p><dl> 
<dt><b>--stylesheet </b><i>FILE</i></dt> 
<dd>Specify an absolute path to a custom stylesheet to format the output.</dd> 
<dt><b>--output FILE</b></dt> 
<dd>Write the document into file.</dd>
</dl>  <h2>OVAL OPERATIONS</h2>
<dl> 
<dt><b>eval [<i>options</i>] INPUT_FILE</b></dt> 

</dl>
<p>Probe the system and evaluate all definitions from OVAL Definition file. Print result of each definition to standard output. The return code is 0 after a successful evaluation. On error, value 1 is returned.</p><p>INPUT_FILE can be either OVAL Definition File or SCAP source data stream, it depends on used options.</p>
<p>Unless --skip-validation is used, the INPUT_FILE is validated using XSD schemas (depending on document type of INPUT_FILE) and rejected if invalid.</p>
<dl> 
<dt><b>--id DEFINITION-ID</b></dt> 
<dd>Evaluate ONLY specified OVAL Definition from OVAL Definition File.</dd> 
<dt><b>--variables FILE</b></dt> 
<dd>Provide external variables expected by OVAL Definition File.</dd> 
<dt><b>--directives FILE</b></dt> 
<dd>Use OVAL Directives content to specify desired results content.</dd> 
<dt><b>--without-syschar</b></dt> 
<dd>Don't provide system characteristics in result file.</dd> 
<dt><b>--results FILE</b></dt> 
<dd>Write OVAL Results into file.</dd> 
<dt><b>--report FILE</b></dt> 
<dd>Create human readable (HTML) report from OVAL Results.</dd> 
<dt><b>--datastream-id ID</b></dt> 
<dd>Uses a data stream with that particular ID from the given data stream collection. If not given the first data stream is used. Only applies if you give source data stream in place of an OVAL file.</dd> 
<dt><b>--oval-id ID</b></dt> 
<dd>Takes component ref with given ID from checks. This allows one to select a particular OVAL component even in cases where there are multiple OVALs in a single data stream.</dd> 
<dt><b>--skip-validation</b></dt> 
<dd>Do not validate input/output files.</dd> 
<dt><b>--fetch-remote-resources</b></dt> 
<dd>Allow download of remote components referenced from data stream.</dd> 
<dt><b>--local-files DIRECTORY</b></dt> 
<dd>Instead of downloading remote data stream components from the network, use data stream components stored locally as files in the given directory. In place of the remote data stream component OpenSCAP will attempt to use a file whose file name is equal to @name attribute of the uri element within the catalog element within the component-ref element in the data stream if such file exists. This option works only with SCAP 1.3 source data streams. It can't be used with SCAP 1.2 source data streams.</dd>
</dl> 
<dl> 
<dt><b>collect [<i>options</i>] definitions-file</b></dt> 

</dl>
<p>Probe the system and gather system characteristics for all objects in OVAL Definition file.</p><dl> 
<dt><b>--id OBJECT-ID</b></dt> 
<dd>Collect system characteristics ONLY for specified OVAL Object.</dd> 
<dt><b>--variables FILE</b></dt> 
<dd>Provide external variables expected by OVAL Definitions.</dd> 
<dt><b>--syschar FILE</b></dt> 
<dd>Write OVAL System Characteristic into file.</dd> 
<dt><b>--skip-validation</b></dt> 
<dd>Do not validate input/output files.</dd>
</dl> 
<dl> 
<dt><b>analyse [<i>options</i>] --results FILE definitions-file syschar-file</b></dt> 

</dl>
<p>In this mode, the oscap tool does not perform data collection on the local system, but relies upon the input file, which may have been generated on another system. The output (OVAL Results) is printed to file specified by <b>--results</b> parameter.</p><dl> 
<dt><b>--variables FILE</b></dt> 
<dd>Provide external variables expected by OVAL Definitions.</dd> 
<dt><b>--directives FILE</b></dt> 
<dd>Use OVAL Directives content to specify desired results content.</dd> 
<dt><b>--skip-validation</b></dt> 
<dd>Do not validate input/output files.</dd>
</dl> 
<dl> 
<dt><b>validate [<i>options</i>] oval-file</b></dt> 

</dl>
<p>Validate given OVAL file against a XML schema. Every found error is printed to the standard error. Return code is 0 if validation succeeds, 1 if validation could not be performed due to some error, 2 if the OVAL document is not valid.</p><dl> 
<dt><b>--definitions</b>, <b>--variables</b>, <b>--syschar</b>, <b>--results</b> <b>--directives</b></dt> 
<dd>Type of the OVAL document is automatically detected by default. If you want enforce certain document type, you can use one of these options.</dd> 
<dt><b>--skip-schematron</b></dt> 
<dd>Turn off Schematron-based validation. It is able to find more errors and inconsistencies but is much slower.</dd>
</dl> <dl> 
<dt><b><b>generate</b> &lt;submodule&gt; [submodule-specific-options]</b></dt> 

</dl>
<p>Generate another document from an OVAL file.</p><dl> 
<dt>Available submodules:</dt> 
 
<dt><b><b>report</b> [<i>options</i>] oval-results-file</b></dt> 

</dl>
<p>Generate a formatted HTML page containing visualisation of an OVAL results file. Unless the --output option is specified it will be written to the standard output.</p><dl> 
<dt><b>--output FILE</b></dt> 
<dd>Write the report to this file instead of standard output.</dd>
</dl>  <h2>CPE OPERATIONS</h2>
<dl> 
<dt><b><b>check</b> name</b></dt> 

</dl>
<p>Check whether name is in correct CPE format.</p>
<p><b><b>match</b> name dictionary.xml</b></p>
<p>Find an exact match of CPE name in the dictionary.</p>
<p><b>validate cpe-dict-file</b></p>
<p>Validate given CPE dictionary file against a XML schema. Every found error is printed to the standard error. Return code is 0 if validation succeeds, 1 if validation could not be performed due to some error, 2 if the XCCDF document is not valid.</p> <h2>DS OPERATIONS</h2>
<dl> 
<dt><b><b>sds-validate</b> SOURCE_DS</b></dt> 

</dl>
<p>Validate given source data stream file against a XML schema. Every found error is printed to the standard error. Return code is 0 if validation succeeds, 1 if validation could not be performed due to some error, 2 if the source data stream is not valid.</p>
<dl> 
<dt><b><b>rds-validate</b> SOURCE_RDS</b></dt> 

</dl>
<p>Validate given result data stream file against a XML schema. Every found error is printed to the standard error. Return code is 0 if validation succeeds, 1 if validation could not be performed due to some error, 2 if the result data stream is not valid.</p>
 <h2>REPORTING BUGS</h2>
<pre>Please report bugs using https://github.com/OpenSCAP/openscap/issues
Make sure you include the full output of `oscap --v` in the bug report.
</pre> <h2>AUTHORS</h2>
<pre>Peter Vrabec &lt;pvrabec@redhat.com&gt;
Šimon Lukašík
Martin Preisler &lt;mpreisle@redhat.com&gt;</pre>
