---
title: "Nagios::StatusLog(3)"
name: "nagios-statuslog"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nagios-statuslog/"
description: "Nagios::StatusLog, Nagios::(Service|Host|Program)::Status – Perl objects to represent the Nagios status file"
---

<p>Nagios::StatusLog, Nagios::(Service|Host|Program)::Status – Perl objects to represent the Nagios status file</p> <h2>DESCRIPTION</h2>
<p>Reads the Nagios status log and returns ::Status objects that can be used to get status information about a host. For Nagios version 2.x logs, pass in the Version =&gt; 2.0 parameter to <b>new()</b>. And similarly, pass in the Version =&gt; 3.0 parameter to <b>new()</b> for Nagios version 3.x logs.</p>

<pre> my $log = Nagios::StatusLog-&gt;new(
                Filename =&gt; &quot;/var/opt/nagios/status.log&quot;,
                Version  =&gt; 1.0
           );
 $localhost = $log-&gt;host( &quot;localhost&quot; );
 print &quot;status of localhost is now &quot;,$localhost-&gt;status(),&quot;\n&quot;;
 $log-&gt;update();
 print &quot;status of localhost is now &quot;,$localhost-&gt;status(),&quot;\n&quot;;
 # for Nagios v2.0
 my $log = Nagios::StatusLog-&gt;new(
                Filename =&gt; &quot;/var/cache/nagios2/status.dat&quot;,
                Version  =&gt; 2.0
           );
 # for Nagios v3.0
 my $log = Nagios::StatusLog-&gt;new(
                Filename =&gt; &quot;/var/cache/nagios3/status.dat&quot;,
                Version  =&gt; 3.0
           );
</pre> <h2>METHODS</h2>
<dl> 
<dt><b>new()</b></dt> 
<dd>Create a new Nagios::StatusLog instance. The object will be initialized for you (using $self-&gt;<b>update()</b>). <br/> Nagios::StatusLog-&gt;new( &quot;/var/opt/nagios/status.log&quot; );</dd> 
<dt><b>update()</b></dt> 
<dd>Updates the internal data structures from the logfile. <br/> $log-&gt;<b>update()</b>;</dd> 
<dt><b>service()</b></dt> 
<dd>Returns a Nagios::Service::Status object. Input arguments can be a host_name and description list, or a Nagios::Service object.  <pre> my $svc_stat = $log-&gt;service( &quot;localhost&quot;, &quot;SSH&quot; );
 my $svc_stat = $log-&gt;service( $localhost_ssh_svc_object );
    </pre> <p>Nagios::Service::Status has the following accessor methods (For V1): <br/> host_name <br/> description <br/> status <br/> current_attempt <br/> state_type <br/> last_check next_check <br/> check_type <br/> checks_enabled <br/> accept_passive_service_checks <br/> event_handler_enabled <br/> last_state_change <br/> problem_has_been_acknowledged <br/> last_hard_state <br/> time_ok <br/> current_notification_number <br/> time_warning <br/> time_critical <br/> process_performance_data <br/> notifications_enabled <br/> latency <br/> scheduled_downtime_depth <br/> is_flapping <br/> plugin_output <br/> percent_state_change <br/> execution_time <br/> time_unknown <br/> failure_prediction_enabled <br/> last_notification <br/> obsess_over_service <br/> flap_detection_enabled</p> </dd> 
<dt><b>list_services()</b></dt> 
<dd>Returns an array of all service descriptions in the status log. Services that may be listed on more than one host are only listed once here.  <pre> my @all_services = $log-&gt;list_services;
    </pre> </dd> 
<dt><b>list_services_on_host()</b></dt> 
<dd>Returns an array of services descriptions for a given host.  <pre> my @host_services = $log-&gt;list_services_on_host($hostname);
 my @host_services = $log-&gt;list_services_on_host($nagios_object);
    </pre> </dd> 
<dt><b>serviceproblems()</b></dt> 
<dd>Returns a hash of all services that are not in an OK state  <pre> my %serviceproblems = $log-&gt;serviceproblems();
    </pre> </dd> 
<dt><b>host()</b></dt> 
<dd>Returns a Nagios::Host::Status object. Input can be a simple host_name, a Nagios::Host object, or a Nagios::Service object.  <pre> my $hst_stat = $log-&gt;host( 'localhost' );
 my $hst_stat = $log-&gt;host( $host_object );
 my $hst_stat = $log-&gt;host( $svc_object );
    </pre> <p>Nagios::Host::Status has the following accessor methods (for V1): <br/> host_name <br/> status <br/> last_check <br/> last_state_change <br/> problem_has_been_acknowledged <br/> time_up <br/> time_down <br/> time_unreachable <br/> last_notification <br/> current_notification_number <br/> notifications_enabled <br/> event_handler_enabled <br/> checks_enabled <br/> flap_detection_enabled <br/> is_flapping <br/> percent_state_change <br/> scheduled_downtime_depth <br/> failure_prediction_enabled <br/> process_performance_data <br/> plugin_output</p> </dd> 
<dt><b>list_hosts()</b></dt> 
<dd>Returns a simple array of host names (no objects).  <pre> my @hosts = $log-&gt;list_hosts;
    </pre> </dd> 
<dt><b>list_hostdowntime()</b></dt> 
<dd>Returns a simple array of host downtimes (no objects)  <pre> my @hostdowntimes = $log-&gt;list_hostdowntime;
    </pre> </dd> 
<dt><b>info()</b> [Nagios v2 &amp; v3 logs only]</dt> 
<dd>Returns a Nagios::Info::Status object. It only has two methods, <b>created()</b> and <b>version()</b>.  <pre> my $i = $log-&gt;info;
 printf &quot;Logfile created at %s unix epoch time for Nagios verion %s\n&quot;,
    $i-&gt;created,
    $i-&gt;version;
    </pre> </dd> 
<dt><b>contact()</b> [Nagios v3 logs only]</dt> 
<dd>Returns a Nagios::Contact::Status object. Input can be a simple contact_name, or a Nagios::Contact object.  <pre> my $c = $log-&gt;contact( 'john' );
 my $c = $log-&gt;contact( $contact_object );
    </pre> <p>Nagios::Contact::Status has the following accessor methods (for v3): <br/> contact_name <br/> modified_attributes <br/> modified_host_attributes <br/> modified_service_attributes <br/> host_notification_period <br/> service_notification_period <br/> last_host_notification <br/> last_service_notification <br/> host_notifications_enabled <br/> service_notifications_enabled</p> </dd> 
<dt><b>hostcomment()</b> [Nagios v3 logs only]</dt> 
<dd>Returns a Nagios::Hostcomment::Status object. Input can be a simple host_name, or a Nagios::Host or Nagios::Service object.  <pre> my $c = $log-&gt;hostcomment( 'localhost' );
 my $c = $log-&gt;hostcomment( $localhost_object );
 my $c = $log-&gt;hostcomment( $localhost_service_object );
 foreach my $id (sort keys %$c) {
     printf &quot;Host %s has a comment[$id] made by %s on %s: %s&quot;,
       $c-&gt;{$id}-&gt;host_name, $c-&gt;{$id}-&gt;author, scalar localtime $c-&gt;{$id}-&gt;entry_time, $c-&gt;{$id}-&gt;comment_data;
 }
    </pre> <p>Nagios::Hostcomment::Status is a perl HASH, keyed with the Nagios comment IDs, where each ID has the following accessor methods (for v3): <br/> host_name <br/> entry_type <br/> comment_id <br/> source <br/> persistent <br/> entry_time <br/> expires <br/> expire_time <br/> author <br/> comment_data</p> </dd> 
<dt><b>servicecomment()</b> [Nagios v3 logs only]</dt> 
<dd>Returns a Nagios::Servicecomment::Status object. Input can be a simple host_name or Nagios::Host object with a service description or Nagios::Service object, or just a Nagios::Service object by itself.  <pre> my $c = $log-&gt;servicecomment( 'localhost', 'SSH' );
 my $c = $log-&gt;servicecomment( $localhost_object, $localhost_ssh_svc_object );
 my $c = $log-&gt;servicecomment( $localhost_ssh_svc_object );
 foreach my $id (sort keys %$c) {
     printf &quot;Service %s on %s  has a comment[$id] made by %s on %s: %s&quot;,
       $c-&gt;{$id}-&gt;service_description, $c-&gt;{$id}-&gt;host_name, $c-&gt;{$id}-&gt;author, scalar localtime $c-&gt;{$id}-&gt;entry_time, $c-&gt;{$id}-&gt;comment_data;
 }
    </pre> <p>Nagios::Servicecomment::Status is a perl HASH, keyed with the Nagios comment IDs, where each ID has the following accessor methods (for v3): <br/> host_name <br/> service_description <br/> entry_type <br/> comment_id <br/> source <br/> persistent <br/> entry_time <br/> expires <br/> expire_time <br/> author <br/> comment_data</p> </dd> 
<dt><b>hostdowntime()</b> [Nagios v3 logs only]</dt> 
<dd>Returns a Nagios::Hostdowntime::Status object. Input can be a simple host_name, or a Nagios::Host or Nagios::Service object.  <pre> my $d = $log-&gt;hostdowntime( 'localhost' );
 my $d = $log-&gt;hostdowntime( $localhost_object );
 my $d = $log-&gt;hostdowntime( $localhost_service_object );
 foreach my $id (sort keys %$d) {
     printf &quot;Host %s has scheduled downtime[$id] made by %s on %s for %.1f hours [%s - %s]: %s&quot;,
       $d-&gt;{$id}-&gt;host_name, $d-&gt;{$id}-&gt;author, scalar localtime $d-&gt;{$id}-&gt;entry_time, ($d-&gt;{$id}-&gt;duration)/3600.0,
         scalar localtime $d-&gt;{$id}-&gt;start_time, scalar localtime $d-&gt;{$id}-&gt;end_time, $d-&gt;{$id}-&gt;comment;
 }
    </pre> <p>Nagios::Hostdowntime::Status is a perl HASH, keyed with the Nagios downtime IDs, where each ID has the following accessor methods (for v3): <br/> host_name <br/> downtime_id <br/> entry_time <br/> start_time <br/> end_time <br/> triggered_by <br/> fixed <br/> duration <br/> author <br/> comment</p> </dd> 
<dt><b>servicedowntime()</b> [Nagios v3 logs only]</dt> 
<dd>Returns a Nagios::Servicedowntime::Status object. Input can be a simple host_name or Nagios::Host object with a service description or Nagios::Service object, or just a Nagios::Service object by itself.  <pre> my $c = $log-&gt;servicedowntime( 'localhost', 'SSH' );
 my $c = $log-&gt;servicedowntime( $localhost_object, $localhost_ssh_svc_object );
 my $c = $log-&gt;servicedowntime( $localhost_ssh_svc_object );
 foreach my $id (sort keys %$d) {
     printf &quot;Service %s on %s has scheduled downtime[$id] made by %s on %s for %.1f hours [%s - %s]: %s&quot;,
       $d-&gt;{$id}-&gt;service_description, $d-&gt;{$id}-&gt;host_name, $d-&gt;{$id}-&gt;author, scalar localtime $d-&gt;{$id}-&gt;entry_time, ($d-&gt;{$id}-&gt;duration)/3600.0,
         scalar localtime $d-&gt;{$id}-&gt;start_time, scalar localtime $d-&gt;{$id}-&gt;end_time, $d-&gt;{$id}-&gt;comment;
 }
    </pre> <p>Nagios::Servicedowntime::Status is a perl HASH, keyed with the Nagios downtime IDs, where each ID has the following accessor methods (for v3): <br/> host_name <br/> service_description <br/> downtime_id <br/> entry_time <br/> start_time <br/> end_time <br/> triggered_by <br/> fixed <br/> duration <br/> author <br/> comment</p> </dd> 
<dt><b>program()</b></dt> 
<dd>Returns a Nagios::Program::Status object. No arguments.  <pre> my $prog_st = $log-&gt;program;
    </pre> <p>Nagios::Program::Status has the following accessor methods (For V1): <br/> program_start <br/> nagios_pid <br/> daemon_mode <br/> last_command_check <br/> last_log_rotation <br/> enable_notifications <br/> execute_service_checks <br/> accept_passive_service_checks <br/> enable_event_handlers <br/> obsess_over_services <br/> enable_flap_detection <br/> enable_failure_prediction <br/> process_performance_data</p> </dd>
</dl> <h2>STRUCTURE</h2>
<p>This module contains 4 packages: Nagios::StatusLog, Nagios::Host::Status, Nagios::Service::Status, and Nagios::Program::Status. The latter 3 of them are mostly generated at compile-time in the BEGIN block. The accessor methods are real subroutines, not AUTOLOAD, so making a ton of calls to this module should be fairly quick. Also, <b>update()</b> is set up to only do what it says - updating from a fresh logfile should not invalidate your existing ::Status objects.</p> <h2>AUTHOR</h2>
<p>Al Tobey &lt;tobeya@tobert.org&gt;</p> <h2>SEE ALSO</h2>
<p>Nagios::Host Nagios::Service</p>
