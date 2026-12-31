---

title: "ubuntu-advantage(1)"
name: "ubuntu-advantage"
section: "1"
letter: "u"
url: "/docs/linux/man/1-ubuntu-advantage/"
description: "pro – Manage Ubuntu Pro services from Canonical"
---

<p>pro – Manage Ubuntu Pro services from Canonical</p>

 <h2>SYNOPSIS</h2>
<pre><code>pro [-h] [--debug] [--version] &lt;command&gt; ...</code></pre><h2>DESCRIPTION</h2>
<p>Ubuntu Pro is a collection of services offered by Canonical to Ubuntu users. The Ubuntu Pro command line tool is used to attach a system to an Ubuntu Pro contract to then enable and disable services from Canonical. The available commands and services are described in more detail below.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show help for pro or for the specified pro command.  </dd> 
<dt><b>--debug</b></dt> 
<dd>Redirect all the debugging logs to the console.  </dd> 
<dt><b>--version</b></dt> 
<dd>Show the Pro Client version and exit.   </dd>
</dl> <h2>COMMANDS</h2>
<dl> 
<dt><b>api</b> [-h] [--show-progress] [--args [OPTIONS ...]] [--data DATA] endpoint</dt> 
<dd>Calls the Client API endpoints. <p>For a list of all of the supported endpoints and their structure, please refer to the Pro Client API reference guide:</p> <p>https://canonical-ubuntu-pro-client.readthedocs-hosted.com/en/latest/references/api/</p>  </dd> 
<dt><b>attach</b> [-h] [--no-auto-enable] [--attach-config ATTACH_CONFIG] [--format {cli,json}] [token]</dt> 
<dd>Attach this machine to an Ubuntu Pro subscription with a token obtained from: https://ubuntu.com/pro/dashboard <p>When running this command without a token, it will generate a short code and prompt you to attach the machine to your Ubuntu Pro account using a web browser.</p> <p>The &quot;attach-config&quot; option can be used to provide a file with the token and optionally, a list of services to enable after attaching. To know more, visit: https://canonical-ubuntu-pro-client.readthedocs-hosted.com/en/latest/howtoguides/how_to_attach_with_config_file/</p> <p>The exit code will be:</p> <p> <br/> * 0: on successful attach <br/> * 1: in case of any error while trying to attach <br/> * 2: if the machine is already attached</p>  </dd> 
<dt><b>auto-attach</b> [-h]</dt> 
<dd>Automatically attach on an Ubuntu Pro cloud instance.  </dd> 
<dt><b>collect-logs</b> [-h] [-o OUTPUT]</dt> 
<dd>Collect logs and relevant system information into a tarball. This information can be later used for triaging/debugging issues.  </dd> 
<dt><b>cve</b> [-h] cve</dt> 
<dd>Show all available information about a given CVE.   </dd> 
<dt><b>cves</b> [-h] [--unfixable] [--fixable]</dt> 
<dd>List the CVE vulnerabilities that affects the system.  </dd> 
<dt><b>config</b> [-h] {show,set,unset} ...</dt> 
<dd>Manage Ubuntu Pro Client configuration on this machine.  </dd> 
<dt><b> show</b> [-h] [key]</dt> 
<dd>Show customizable configuration settings.  </dd> 
<dt><b> set</b> [-h] key_value_pair</dt> 
<dd>Set and apply Ubuntu Pro configuration settings.  </dd> 
<dt><b> unset</b> [-h] key</dt> 
<dd>Unset an Ubuntu Pro configuration setting, restoring the default value.  </dd> 
<dt><b>detach</b> [-h] [--assume-yes] [--format {cli,json}]</dt> 
<dd>Detach this machine from an Ubuntu Pro subscription.  </dd> 
<dt><b>disable</b> [-h] [--assume-yes] [--format {cli,json}] [--purge] service [service ...]</dt> 
<dd>Disable one or more Ubuntu Pro services.  </dd> 
<dt><b>enable</b> [-h] [--access-only] [--assume-yes] [--auto] [--beta] [--format {cli,json}] [--variant VARIANT] [service ...]</dt> 
<dd>Activate and configure this machine's access to one or more Ubuntu Pro services.  </dd> 
<dt><b>fix</b> [-h] [--dry-run] [--no-related] security_issue</dt> 
<dd>Inspect and resolve Common Vulnerabilities and Exposures (CVEs) and Ubuntu Security Notices (USNs) on this machine. <p>The exit code will be:</p> <p> <br/> * 0: the fix was successfully applied or the system is not affected <br/> * 1: the fix cannot be applied <br/> * 2: the fix was applied but requires a reboot before it takes effect</p>  </dd> 
<dt><b>help</b> [-h] [--format {tabular,json,yaml}] [--all] [service]</dt> 
<dd>Provide detailed information about Ubuntu Pro services.  </dd> 
<dt><b>refresh</b> [-h] [{contract,config,messages}]</dt> 
<dd>Refresh three distinct Ubuntu Pro related artifacts in the system: <p> <br/> * contract: Update contract details from the server. <br/> * config: Reload the config file. <br/> * messages: Update APT and MOTD messages related to Pro.</p> <p>You can individually target any of the three specific actions, by passing the target name to the command. If no target is specified, all targets are refreshed.</p>   </dd> 
<dt><b>security-status</b> [-h] [--format {json,yaml,text}] [--thirdparty | --unavailable | --esm-infra | --esm-apps]</dt> 
<dd>Show security updates for packages in the system, including all available Expanded Security Maintenance (ESM) related content. <p>Shows counts of how many packages are supported for security updates in the system.</p> <p>If the format is set to JSON or YAML it shows a summary of the installed packages based on the origin:</p> <p> <br/> - main/restricted/universe/multiverse: Packages from the Ubuntu archive. <br/> - esm-infra/esm-apps: Packages from the ESM archive. <br/> - third-party: Packages installed from non-Ubuntu sources. <br/> - unknown: Packages which don't have an installation source (like local <br/> deb packages or packages for which the source was removed).</p> <p>The output contains basic information about Ubuntu Pro. For a complete status on Ubuntu Pro services, run 'pro status'.</p>   </dd> 
<dt><b>status</b> [-h] [--wait] [--format {tabular,json,yaml}] [--simulate-with-token TOKEN] [--all]</dt> 
<dd>Report current status of Ubuntu Pro services on system. <p>This shows whether this machine is attached to an Ubuntu Pro support contract. When attached, the report includes the specific support contract details including contract name, expiry dates, and the status of each service on this system.</p> <p>The attached status output has four columns:</p> <p> <br/> * SERVICE: Name of the service. <br/> * ENTITLED: Whether the contract to which this machine is attached <br/> entitles use of this service. Possible values are: yes or no. <br/> * STATUS: Whether the service is enabled on this machine. Possible <br/> values are: enabled, disabled, n/a (if your contract entitles <br/> you to the service, but it isn't available for this machine) or - (if <br/> you aren't entitled to this service). <br/> * DESCRIPTION: A brief description of the service.</p> <p>The unattached status output instead has three columns. SERVICE and DESCRIPTION are the same as above, and there is the addition of:</p> <p> <br/> * AVAILABLE: Whether this service would be available if this machine <br/> were attached. The possible values are yes or no.</p> <p>If &quot;simulate-with-token&quot; is used, then the output has five columns. SERVICE, AVAILABLE, ENTITLED and DESCRIPTION are the same as mentioned above, and AUTO_ENABLED shows whether the service is set to be enabled when that token is attached.</p> <p>If the &quot;all&quot; flag is set, beta and unavailable services are also listed in the output.</p>   </dd> 
<dt><b>system</b> [-h] {reboot-required} ...</dt> 
<dd>Output system-related information about Pro services.  </dd> 
<dt><b> reboot-required</b> [-h]</dt> 
<dd>Report the current reboot-required status for the machine. <p>This command will output one of the three following states for the machine regarding reboot:</p> <p> <br/> * no: The machine doesn't require a reboot. <br/> * yes: The machine requires a reboot. <br/> * yes-kernel-livepatches-applied: There are only kernel-related <br/> packages that require a reboot, but Livepatch has already provided <br/> patches for the current running kernel. The machine still needs a <br/> reboot, but you can assess if the reboot can be performed in the <br/> nearest maintenance window.</p>      </dd>
</dl> <h2>SERVICES</h2>
<dl> 
<dt><b>Anbox Cloud (anbox-cloud)</b></dt> 
<dd>Anbox Cloud lets you stream mobile apps securely, at any scale, to any device, letting you focus on your apps. Run Android in system containers on public or private clouds with ultra low streaming latency. When the anbox-cloud service is enabled, by default, the Appliance variant is enabled. Enabling this service allows orchestration to provision a PPA with the Anbox Cloud resources. This step also configures the Anbox Management Service (AMS) with the necessary image server credentials. <p>To learn more about Anbox Cloud, see https://anbox-cloud.io</p>  </dd> 
<dt><b>Common Criteria EAL2 Provisioning (cc-eal)</b></dt> 
<dd>Common Criteria is an Information Technology Security Evaluation standard (ISO/IEC IS 15408) for computer security certification. Ubuntu 16.04 has been evaluated to assurance level EAL2 through CSEC. The evaluation was performed on Intel x86_64, IBM Power8 and IBM Z hardware platforms.  </dd> 
<dt><b>CIS Audit (cis)/Ubuntu Security Guide (usg)</b></dt> 
<dd>Ubuntu Security Guide is a tool for hardening and auditing, allowing for environment-specific customizations. It enables compliance with profiles such as DISA-STIG and the CIS benchmarks. <p>Find out more at https://ubuntu.com/security/certifications/docs/usg</p>  </dd> 
<dt><b>Expanded Security Maintenance for Infrastructure (esm-infra)</b></dt> 
<dd>Expanded Security Maintenance for Infrastructure provides access to a private PPA which includes available high and critical CVE fixes for Ubuntu LTS packages in the Ubuntu Main repository between the end of the standard Ubuntu LTS security maintenance and its end of life. It is enabled by default with Ubuntu Pro. <p>You can find out more about the service at https://ubuntu.com/security/esm</p>  </dd> 
<dt><b>Expanded Security Maintenance for Applications (esm-apps)</b></dt> 
<dd>Expanded Security Maintenance for Applications is enabled by default on entitled workloads. It provides access to a private PPA which includes available high and critical CVE fixes for Ubuntu LTS packages in the Ubuntu Main and Ubuntu Universe repositories from the Ubuntu LTS release date until its end of life. <p>You can find out more about the esm service at https://ubuntu.com/security/esm</p>  </dd> 
<dt><b>FIPS 140-2 certified modules (fips)</b></dt> 
<dd>Installs FIPS 140 crypto packages for FedRAMP, FISMA and compliance use cases. Note that &quot;fips&quot; does not provide security patching. For FIPS certified modules with security patches please see &quot;fips-updates&quot;. If you are unsure, choose &quot;fips-updates&quot; for maximum security. <p>Find out more at https://ubuntu.com/security/fips</p>   </dd> 
<dt><b>FIPS 140-2 certified modules with updates (fips-updates)</b></dt> 
<dd>fips-updates installs FIPS 140 crypto packages including all security patches for those modules that have been provided since their certification date. <p>You can find out more at https://ubuntu.com/security/fips</p>  </dd> 
<dt><b>Landscape (landscape)</b></dt> 
<dd>Landscape Client can be installed on this machine and enrolled in Canonical's Landscape SaaS: https://landscape.canonical.com or a self-hosted Landscape: https://ubuntu.com/landscape/install <p>Landscape allows you to manage many machines as easily as one, with an intuitive dashboard and API interface for automation, hardening, auditing, and more.</p> <p>Find out more about Landscape at https://ubuntu.com/landscape</p>  </dd> 
<dt><b>Livepatch Service (livepatch)</b></dt> 
<dd>Livepatch provides selected high and critical kernel CVE fixes and other non-security bug fixes as kernel livepatches. Livepatches are applied without rebooting a machine which drastically limits the need for unscheduled system reboots. Due to the nature of fips compliance, livepatches cannot be enabled on fips-enabled systems. <p>You can find out more about Ubuntu Kernel Livepatch service at https://ubuntu.com/security/livepatch</p>  </dd> 
<dt><b>ROS ESM Security Updates (ros)</b></dt> 
<dd>ros provides access to a private PPA which includes security-related updates for available high and critical CVE fixes for Robot Operating System (ROS) packages. For access to ROS ESM and security updates, both esm-infra and esm-apps services will also be enabled. To get additional non-security updates, enable ros-updates. <p>You can find out more about the ROS ESM service at https://ubuntu.com/robotics/ros-esm</p>   </dd> 
<dt><b>ROS ESM All Updates (ros-updates)</b></dt> 
<dd>ros-updates provides access to a private PPA that includes non-security-related updates for Robot Operating System (ROS) packages. For full access to ROS ESM, security and non-security updates, the esm-infra, esm-apps, and ros services will also be enabled. <p>You can find out more about the ROS ESM service at https://ubuntu.com/robotics/ros-esm</p>   </dd>
</dl> <h2>CONFIGURATION SETTINGS</h2>
<dl> 
<dt><b>http_proxy</b></dt> 
<dd>If set, pro will use the specified http proxy when making any http requests  </dd> 
<dt><b>https_proxy</b></dt> 
<dd>If set, pro will use the specified https proxy when making any https requests  </dd> 
<dt><b>apt_http_proxy</b> [DEPRECATED]</dt> 
<dd>If set, pro will configure apt to use the specified http proxy by writing a apt config file to /etc/apt/apt.conf.d/90ubuntu-advantage-aptproxy. (Please use <b>global_apt_http_proxy</b>)  </dd> 
<dt><b>apt_https_proxy</b> [DEPRECATED]</dt> 
<dd>If set, pro will configure apt to use the specified https proxy by writing a apt config file to /etc/apt/apt.conf.d/90ubuntu-advantage-aptproxy. (Please use <b>global_apt_https_proxy</b>)  </dd> 
<dt><b>global_apt_http_proxy</b></dt> 
<dd>If set, pro will configure apt to use the specified http proxy by writing a apt config file to /etc/apt/apt.conf.d/90ubuntu-advantage-aptproxy. Set this if you prefer a global proxy for all resources, not just the ones from <i>esm.ubuntu.com</i><b></b>  </dd> 
<dt><b>global_apt_https_proxy</b></dt> 
<dd>If set, pro will configure apt to use the specified https proxy by writing a apt config file to /etc/apt/apt.conf.d/90ubuntu-advantage-aptproxy. Set this if you prefer a global proxy for all resources, not just the ones from <i>esm.ubuntu.com</i><b></b>  </dd> 
<dt><b>ua_apt_http_proxy</b></dt> 
<dd>If set, pro will configure apt to use the specified http proxy by writing a apt config file to /etc/apt/apt.conf.d/90ubuntu-advantage-aptproxy. This proxy is limited to accessing resources from <i>esm.ubuntu.com</i><b></b>  </dd> 
<dt><b>ua_apt_https_proxy</b></dt> 
<dd>If set, pro will configure apt to use the specified https proxy by writing a apt config file to /etc/apt/apt.conf.d/90ubuntu-advantage-aptproxy. This proxy is limited to accessing resources from <i>esm.ubuntu.com</i><b></b>  </dd> 
<dt><b>&lt;job_name&gt;_timer</b></dt> 
<dd>Sets the timer running interval for a specific job. Those intervals are checked every time the systemd timer runs.  </dd> 
<dt><b>apt_news</b></dt> 
<dd>If set to false, the Pro client will no longer display apt news messages on the output of apt upgrade.  </dd> 
<dt><b>apt_news_url</b></dt> 
<dd>Sets the url where the Pro client will consume apt news information from.  </dd>
</dl>
<p>If needed, authentication to the proxy server can be performed by setting username and password in the URL itself, as in:</p>
<pre>  http_proxy: http://&lt;username&gt;:&lt;password&gt;@&lt;fqdn&gt;:&lt;port&gt;</pre>

 <h2>PRO UPGRADE DAEMON</h2>
<p>Ubuntu Pro client sets up a daemon on supported platforms (currently on Azure and GCP) to detect if an Ubuntu Pro license is purchased for the machine. If an Ubuntu Pro license is detected, then the machine is automatically attached. If you are uninterested in Ubuntu Pro services, you can safely stop and disable the daemon using systemctl:</p>
<p>sudo systemctl stop ubuntu-advantage.service sudo systemctl disable ubuntu-advantage.service</p>
 <h2>TIMER JOBS</h2>
<p>Ubuntu Pro client sets up a systemd timer to run jobs that need to be executed recurrently. The timer itself ticks every 5 minutes on average, and decides which jobs need to be executed based on their intervals.</p>
<p>Jobs are executed by the timer script if the script has not yet run successfully, or their interval since last successful run is already exceeded. There is a random delay applied to the timer, to desynchronize job execution time on machines spinned at the same time, avoiding multiple synchronized calls to the same service.</p>
<p>Current jobs being checked and executed are:</p>
<dl> 
<dt><b><b>update_messaging</b></b></dt> 
<dd>Makes sure that the MOTD and APT messages match the available/enabled services on the system, showing information about available packages or security updates.  </dd> 
<dt><b><b>metering</b></b></dt> 
<dd>If attached, this job will ping the Canonical servers telling which services are enabled on the machine.   </dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Please report bugs either by running `ubuntu-bug ubuntu-advantage-tools` or login to Launchpad and navigate to https://bugs.launchpad.net/ubuntu/+source/ubuntu-advantage-tools/+filebug</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2019-2025 Canonical Ltd.</p>
