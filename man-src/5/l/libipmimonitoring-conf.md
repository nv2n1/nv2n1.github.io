---
title: "libipmimonitoring.conf(5)"
name: "libipmimonitoring-conf"
section: "5"
letter: "l"
url: "/docs/linux/man/5-libipmimonitoring-conf/"
description: "freeipmi_interpret_sensor.conf – specify sensor interpretation rules"
---

<p>freeipmi_interpret_sensor.conf – specify sensor interpretation rules</p> <h2>DESCRIPTION</h2>
<p>The <b>/etc/freeipmi//freeipmi_interpret_sensor.conf</b> defines how IPMI sensors should be interpreted. IPMI based sensors specify a number of states/thresholds when they are read. Based on those states/thresholds, libraries and tools such as <b><a href="/docs/linux/man/3-libfreeipmi/">libfreeipmi</a>(3),</b> <b><a href="/docs/linux/man/3-libipmimonitoring/">libipmimonitoring</a>(3)</b> and <b><a href="/docs/linux/man/8-ipmi-sensors/">ipmi-sensors</a>(8)</b> can report if a sensor reading is &quot;good&quot; or &quot;bad&quot; via a report of a NOMINAL, WARNING, or CRITICAL state.</p>
<p>Each of the states listed below are (hopefully) descriptive enough to describe the state conditions that may be set/unset for each sensor type. For more detailed information on each of the individual states listed below, please see the IPMI Specification &quot;Sensor and Event Code Tables&quot;. <b><a href="/docs/linux/man/8-ipmi-sensors/">Ipmi-sensors</a>(8)</b> can be used to determine the sensor types and the states/thresholds that exist on a system by outputting very verbose output and seeing what types of Assertion or Deassertion events are possible.</p>
<p>The possible values for all states/thresholds below are:</p>
<p>Nominal - Signal Nominal reading if state/threshold tripped</p>
<p>Warning - Signal Warning reading if state/treshold tripped</p>
<p>Critical - Signal Critical reading if state/threshold tripped</p>
<p>Not all IPMI sensor types and event types are currently supported. If you would like more to be supported, please e-mail the FreeIPMI mailing list.</p>
<p>The default values selected for individual states/thresholds being tripped are based on best guesses and motherboards being analyzed. If you think they should be changed, please e-mail the FreeIPMI mailing list to discuss what the defaults should be.</p>
<p>Most default interpretations can be determined quite easily and can meet the needs of most users. For example, a reading of &quot;Performance_Met&quot; is normally better than &quot;Performance_Lags&quot;. However, some sensors can be ambiguous and depend completely on the manufacturer. For example, &quot;State_Asserted&quot; vs. &quot;State_Deasserted&quot; are completely at the interpretation of the vendor. Users are advised to adjust the interpretations below as needed for their machines.</p>
<p>Every group of state conditions below includes a configuration for &quot;No_Event&quot;. This is the condition under which no sensor states/events have occurred or are triggered. Under most conditions, a mapping to &quot;Nominal&quot; is preferred. However, under some circumstances, it may be useful to report something else. For example, if a sensor on a particular motherboard is required to report a state/event, a no sensor state condition could indicate a broken a sensor. This is highly dependent on the motherboard.</p> <h2>FORMAT</h2>
<p>The configuration options that can be specified in the configuration file are listed below. Each configuration option must be listed on a separate line. Arguments for an option are separated by any amount of whitespace. Multiple arguments are also separated by whitespace. Comments can be marked by using the pound sign (&quot;#&quot;) character, and lines can be continued on the next using backslash (&quot;\&quot;).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>IPMI_Threshold_Sensor</b></dt> 
<dd>The following states correspond to threshold sensors. This normally applies to sensors that measure non-discrete values, such as temperatures, voltages, RPM, etc.</dd>
</dl> <dl> 
<dt><b>IPMI_Threshold_Sensor_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Threshold_Sensor_At_Or_Below_Lower_Non_Critical_Threshold</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Threshold_Sensor_At_Or_Below_Lower_Critical_Threshold</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Threshold_Sensor_At_Or_Below_Lower_Non_Recoverable_Threshold</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Threshold_Sensor_At_Or_Above_Upper_Non_Critical_Threshold</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Threshold_Sensor_At_Or_Above_Upper_Critical_Threshold</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Threshold_Sensor_At_Or_Above_Upper_Non_Recoverable_Threshold</b></dt> 
<dd>Defaults to Critical.</dd>
</dl> <dl> 
<dt><b>IPMI_Temperature_State</b></dt> 
<dd>The following states correspond to Temperature sensors that report an assertion or deassertion.</dd>
</dl> <dl> 
<dt><b>IPMI_Temperature_State_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Temperature_State_Deasserted</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Temperature_State_Asserted</b></dt> 
<dd>Defaults to Warning.</dd>
</dl> <dl> 
<dt><b>IPMI_Temperature_Limit</b></dt> 
<dd>The following states correspond to Temperature sensors that report on limits.</dd>
</dl> <dl> 
<dt><b>IPMI_Temperature_Limit_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Temperature_Limit_Not_Exceeded</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Temperature_Limit_Exceeded</b></dt> 
<dd>Defaults to Critical.</dd>
</dl> <dl> 
<dt><b>IPMI_Temperature_Transition_Severity</b></dt> 
<dd>The following states correspond to Temperature sensors that report on device severity.</dd>
</dl> <dl> 
<dt><b>IPMI_Temperature_Transition_Severity_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Temperature_Transition_Severity_Transition_To_OK</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Temperature_Transition_Severity_Transition_To_Non_Critical_From_OK</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Temperature_Transition_Severity_Transition_To_Critical_From_Less_Severe</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Temperature_Transition_Severity_Transition_To_Non_Recoverable_From_Less_Severe</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Temperature_Transition_Severity_Transition_To_Non_Critical_From_More_Severe</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Temperature_Transition_Severity_Transition_To_Critical_From_Non_Recoverable</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Temperature_Transition_Severity_Transition_To_Non_Recoverable</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Temperature_Transition_Severity_Monitor</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Temperature_Transition_Severity_Informational</b></dt> 
<dd>Defaults to Nominal.</dd>
</dl> <dl> 
<dt><b>IPMI_Voltage_State</b></dt> 
<dd>The following states correspond to Voltage sensors that report an assertion or deassertion.</dd>
</dl> <dl> 
<dt><b>IPMI_Voltage_State_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Voltage_State_Deasserted</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Voltage_State_Asserted</b></dt> 
<dd>Defaults to Warning.</dd>
</dl> <dl> 
<dt><b>IPMI_Voltage_Limit</b></dt> 
<dd>The following states correspond to Voltage sensors that report on limits.</dd>
</dl> <dl> 
<dt><b>IPMI_Voltage_Limit_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Voltage_Limit_Not_Exceeded</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Voltage_Limit_Exceeded</b></dt> 
<dd>Defaults to Critical.</dd>
</dl> <dl> 
<dt><b>IPMI_Voltage_Performance</b></dt> 
<dd>The following states correspond to Voltage sensors that report on performance.</dd>
</dl> <dl> 
<dt><b>IPMI_Voltage_Performance_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Voltage_Performance_Met</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Voltage_Performance_Lags</b></dt> 
<dd>Defaults to Critical.</dd>
</dl> <dl> 
<dt><b>IPMI_Voltage_Transition_Severity</b></dt> 
<dd>The following states correspond to Voltage sensors that report on device severity.</dd>
</dl> <dl> 
<dt><b>IPMI_Voltage_Transition_Severity_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Voltage_Transition_Severity_Transition_To_OK</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Voltage_Transition_Severity_Transition_To_Non_Critical_From_OK</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Voltage_Transition_Severity_Transition_To_Critical_From_Less_Severe</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Voltage_Transition_Severity_Transition_To_Non_Recoverable_From_Less_Severe</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Voltage_Transition_Severity_Transition_To_Non_Critical_From_More_Severe</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Voltage_Transition_Severity_Transition_To_Critical_From_Non_Recoverable</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Voltage_Transition_Severity_Transition_To_Non_Recoverable</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Voltage_Transition_Severity_Monitor</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Voltage_Transition_Severity_Informational</b></dt> 
<dd>Defaults to Nominal.</dd>
</dl> <dl> 
<dt><b>IPMI_Current_Transition_Severity</b></dt> 
<dd>The following states correspond to Current sensors that report on device severity.</dd>
</dl> <dl> 
<dt><b>IPMI_Current_Transition_Severity_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Current_Transition_Severity_Transition_To_OK</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Current_Transition_Severity_Transition_To_Non_Critical_From_OK</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Current_Transition_Severity_Transition_To_Critical_From_Less_Severe</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Current_Transition_Severity_Transition_To_Non_Recoverable_From_Less_Severe</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Current_Transition_Severity_Transition_To_Non_Critical_From_More_Severe</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Current_Transition_Severity_Transition_To_Critical_From_Non_Recoverable</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Current_Transition_Severity_Transition_To_Non_Recoverable</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Current_Transition_Severity_Monitor</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Current_Transition_Severity_Informational</b></dt> 
<dd>Defaults to Nominal.</dd>
</dl> <dl> 
<dt><b>IPMI_Fan_State</b></dt> 
<dd>The following states correspond to Fan sensors that report an assertion or deassertion.</dd>
</dl> <dl> 
<dt><b>IPMI_Fan_State_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Fan_State_Deasserted</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Fan_State_Asserted</b></dt> 
<dd>Defaults to Warning.</dd>
</dl> <dl> 
<dt><b>IPMI_Fan_Transition_Severity</b></dt> 
<dd>The following states correspond to Fan sensors that report on device severity.</dd>
</dl> <dl> 
<dt><b>IPMI_Fan_Transition_Severity_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Fan_Transition_Severity_Transition_To_OK</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Fan_Transition_Severity_Transition_To_Non_Critical_From_OK</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Fan_Transition_Severity_Transition_To_Critical_From_Less_Severe</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Fan_Transition_Severity_Transition_To_Non_Recoverable_From_Less_Severe</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Fan_Transition_Severity_Transition_To_Non_Critical_From_More_Severe</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Fan_Transition_Severity_Transition_To_Critical_From_Non_Recoverable</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Fan_Transition_Severity_Transition_To_Non_Recoverable</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Fan_Transition_Severity_Monitor</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Fan_Transition_Severity_Informational</b></dt> 
<dd>Defaults to Nominal.</dd>
</dl> <dl> 
<dt><b>IPMI_Fan_Device_Present</b></dt> 
<dd>The following states correspond to Fan sensors that report on device installation.</dd>
</dl> <dl> 
<dt><b>IPMI_Fan_Device_Present_Device_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Fan_Device_Present_Device_Removed_Device_Absent</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Fan_Device_Present_Device_Inserted_Device_Present</b></dt> 
<dd>Defaults to Nominal.</dd>
</dl> <dl> 
<dt><b>IPMI_Power_Supply_Transition_Severity</b></dt> 
<dd>The following states correspond to Power Supply sensors that report on device severity.</dd>
</dl> <dl> 
<dt><b>IPMI_Power_Supply_Transition_Severity_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Power_Supply_Transition_Severity_Transition_To_OK</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Power_Supply_Transition_Severity_Transition_To_Non_Critical_From_OK</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Power_Supply_Transition_Severity_Transition_To_Critical_From_Less_Severe</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Power_Supply_Transition_Severity_Transition_To_Non_Recoverable_From_Less_Severe</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Power_Supply_Transition_Severity_Transition_To_Non_Critical_From_More_Severe</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Power_Supply_Transition_Severity_Transition_To_Critical_From_Non_Recoverable</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Power_Supply_Transition_Severity_Transition_To_Non_Recoverable</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Power_Supply_Transition_Severity_Monitor</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Power_Supply_Transition_Severity_Informational</b></dt> 
<dd>Defaults to Nominal.</dd>
</dl> <dl> 
<dt><b>IPMI_Fan_Transition_Availability</b></dt> 
<dd>The following states correspond to Fan sensors that report on device availability.</dd>
</dl> <dl> 
<dt><b>IPMI_Fan_Transition_Availability_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Fan_Transition_Availability_To_Running</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Fan_Transition_Availability_To_In_Test</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Fan_Transition_Availability_To_Power_Off</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Fan_Transition_Availability_To_On_Line</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Fan_Transition_Availability_To_Off_Line</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Fan_Transition_Availability_To_Off_Duty</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Fan_Transition_Availability_To_Degraded</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Fan_Transition_Availability_To_Power_Save</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Fan_Transition_Availability_Install_Error</b></dt> 
<dd>Defaults to Critical.</dd>
</dl> <dl> 
<dt><b>IPMI_Fan_Redundancy</b></dt> 
<dd>The following states correspond to Fan sensors that report on redundancy.</dd>
</dl> <dl> 
<dt><b>IPMI_Fan_Redundancy_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Fan_Redundancy_Fully_Redundant</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Fan_Redundancy_Redundancy_Lost</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Fan_Redundancy_Redundancy_Degraded</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Fan_Redundancy_Non_Redundant_Sufficient_Resources_From_Redundant</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Fan_Redundancy_Non_Redundant_Sufficient_Resources_From_Insufficient_Redundancy</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Fan_Redundancy_Non_Redundant_Insufficient_Resources</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Fan_Redundancy_Redundancy_Degraded_From_Fully_Redundant</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Fan_Redundancy_Redundancy_Degraded_From_Non_Redundant</b></dt> 
<dd>Defaults to Warning.</dd>
</dl> <dl> 
<dt><b>IPMI_Physical_Security</b></dt> 
<dd>The following states correspond to Physical Security sensors w/ Physical Security specific output states.</dd>
</dl> <dl> 
<dt><b>IPMI_Physical_Security_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Physical_Security_General_Chassis_Intrusion</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Physical_Security_Drive_Bay_Intrusion</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Physical_Security_IO_Card_Intrusion</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Physical_Security_Processor_Area_Intrusion</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Physical_Security_LAN_Leash_Lost</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Physical_Security_Unauthorized_Dock_Undock</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Physical_Security_FAN_Area_Intrusion</b></dt> 
<dd>Defaults to Critical.</dd>
</dl> <dl> 
<dt><b>IPMI_Platform_Security_Violation_Attempt</b></dt> 
<dd>The following states correspond to Platform Violation Attempt sensors w/ Platform Security Violation Attempt specific output states.</dd>
</dl> <dl> 
<dt><b>IPMI_Platform_Security_Violation_Attempt_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Platform_Security_Violation_Attempt_Secure_Mode_Violation_Attempt</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Platform_Security_Violation_Attempt_Pre_Boot_Password_Violation_User_Password</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Platform_Security_Violation_Attempt_Pre_Boot_Password_Violation_Attempt_Setup_Password</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Platform_Security_Violation_Attempt_Pre_Boot_Password_Violation_Network_Boot_Password</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Platform_Security_Violation_Attempt_Other_Pre_Boot_Password_Violation</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Platform_Security_Violation_Attempt_Out_Of_Band_Access_Password_Violation</b></dt> 
<dd>Defaults to Critical.</dd>
</dl> <dl> 
<dt><b>IPMI_Processor</b></dt> 
<dd>The following states correspond to Processor sensors w/ Processor specific output states.</dd>
</dl> <dl> 
<dt><b>IPMI_Processor_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Processor_IERR</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Processor_Thermal_Trip</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Processor_FRB1_BIST_Failure</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Processor_FRB2_Hang_In_POST_Failure</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Processor_FRB3_Processor_Startup_Initialization_Failure</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Processor_Configuration_Error</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Processor_SMBIOS_Uncorrectable_CPU_Complex_Error</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Processor_Processor_Presence_Detected</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Processor_Processor_Disabled</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Processor_Terminator_Presence_Detected</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Processor_Processor_Automatically_Throttled</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Processor_Machine_Check_Exception</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Processor_Correctable_Machine_Check_Error</b></dt> 
<dd>Defaults to Warning.</dd>
</dl> <dl> 
<dt><b>IPMI_Processor_State</b></dt> 
<dd>The following states correspond to Processor sensors that report an assertion or deassertion.</dd>
</dl> <dl> 
<dt><b>IPMI_Processor_State_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Processor_State_Deasserted</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Processor_State_Asserted</b></dt> 
<dd>Defaults to Critical.</dd>
</dl> <dl> 
<dt><b>IPMI_Power_Supply</b></dt> 
<dd>The following states correspond to Power Supply sensors w/ Power Supply specific output states.</dd>
</dl> <dl> 
<dt><b>IPMI_Power_Supply_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Power_Supply_Presence_Detected</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Power_Supply_Power_Supply_Failure_Detected</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Power_Supply_Predictive_Failure</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Power_Supply_Power_Supply_Input_Lost_AC_DC</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Power_Supply_Power_Supply_Input_Lost_Or_Out_Of_Range</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Power_Supply_Power_Supply_Input_Out_Of_Range_But_Present</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Power_Supply_Configuration_Error</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Power_Supply_Power_Supply_Inactive</b></dt> 
<dd>Defaults to Warning.</dd>
</dl> <dl> 
<dt><b>IPMI_Power_Supply_State</b></dt> 
<dd>The following states correspond to Power_Supply sensors that report an assertion or deassertion.</dd>
</dl> <dl> 
<dt><b>IPMI_Power_Supply_State_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Power_Supply_State_Deasserted</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Power_Supply_State_Asserted</b></dt> 
<dd>Defaults to Nominal.</dd>
</dl> <dl> 
<dt><b>IPMI_Power_Supply_Redundancy</b></dt> 
<dd>The following states correspond to Power Supply sensors that report on redundancy.</dd>
</dl> <dl> 
<dt><b>IPMI_Power_Supply_Redundancy_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Power_Supply_Redundancy_Fully_Redundant</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Power_Supply_Redundancy_Redundancy_Lost</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Power_Supply_Redundancy_Redundancy_Degraded</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Power_Supply_Redundancy_Non_Redundant_Sufficient_Resources_From_Redundant</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Power_Supply_Redundancy_Non_Redundant_Sufficient_Resources_From_Insufficient_Redundancy</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Power_Supply_Redundancy_Non_Redundant_Insufficient_Resources</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Power_Supply_Redundancy_Redundancy_Degraded_From_Fully_Redundant</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Power_Supply_Redundancy_Redundancy_Degraded_From_Non_Redundant</b></dt> 
<dd>Defaults to Warning.</dd>
</dl> <dl> 
<dt><b>IPMI_Power_Unit</b></dt> 
<dd>The following states correspond to Power Unit sensors w/ Power Unit specific output states.</dd>
</dl> <dl> 
<dt><b>IPMI_Power_Unit_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Power_Unit_Power_Off_Power_Down</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Power_Unit_Power_Cycle</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Power_Unit_240VA_Power_Down</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Power_Unit_Interlock_Power_Down</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Power_Unit_AC_Lost</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Power_Unit_Soft_Power_Control_Failure</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Power_Unit_Power_Unit_Failure_Detected</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Power_Unit_Predictive_Failure</b></dt> 
<dd>Defaults to Critical.</dd>
</dl> <dl> 
<dt><b>IPMI_Power_Unit_Device_Present</b></dt> 
<dd>The following states correspond to Power Unit sensors that report on device installation.</dd>
</dl> <dl> 
<dt><b>IPMI_Power_Unit_Device_Present_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Power_Unit_Device_Present_Device_Removed_Device_Absent</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Power_Unit_Device_Present_Device_Inserted_Device_Present</b></dt> 
<dd>Defaults to Nominal.</dd>
</dl> <dl> 
<dt><b>IPMI_Power_Unit_Redundancy</b></dt> 
<dd>The following states correspond to Power Unit sensors that report on redundancy.</dd>
</dl> <dl> 
<dt><b>IPMI_Power_Unit_Redundancy_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Power_Unit_Redundancy_Fully_Redundant</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Power_Unit_Redundancy_Redundancy_Lost</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Power_Unit_Redundancy_Redundancy_Degraded</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Power_Unit_Redundancy_Non_Redundant_Sufficient_Resources_From_Redundant</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Power_Unit_Redundancy_Non_Redundant_Sufficient_Resources_From_Insufficient_Redundancy</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Power_Unit_Redundancy_Non_Redundant_Insufficient_Resources</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Power_Unit_Redundancy_Redundancy_Degraded_From_Fully_Redundant</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Power_Unit_Redundancy_Redundancy_Degraded_From_Non_Redundant</b></dt> 
<dd>Defaults to Warning.</dd>
</dl> <dl> 
<dt><b>IPMI_Cooling_Device_Redundancy</b></dt> 
<dd>The following states correspond to Cooling Device sensors that report on redundancy.</dd>
</dl> <dl> 
<dt><b>IPMI_Cooling_Device_Redundancy_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Cooling_Device_Redundancy_Fully_Redundant</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Cooling_Device_Redundancy_Redundancy_Lost</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Cooling_Device_Redundancy_Redundancy_Degraded</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Cooling_Device_Redundancy_Non_Redundant_Sufficient_Resources_From_Redundant</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Cooling_Device_Redundancy_Non_Redundant_Sufficient_Resources_From_Insufficient_Redundancy</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Cooling_Device_Redundancy_Non_Redundant_Insufficient_Resources</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Cooling_Device_Redundancy_Redundancy_Degraded_From_Fully_Redundant</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Cooling_Device_Redundancy_Redundancy_Degraded_From_Non_Redundant</b></dt> 
<dd>Defaults to Warning.</dd>
</dl> <dl> 
<dt><b>IPMI_Memory</b></dt> 
<dd>The following states correspond to Memory sensors w/ Memory specific output states.</dd>
</dl> <dl> 
<dt><b>IPMI_Memory_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Memory_Correctable_Memory_Error</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Memory_Uncorrectable_Memory_Error</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Memory_Parity</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Memory_Memory_Scrub_Failed</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Memory_Memory_Device_Disabled</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Memory_Correctable_Memory_Error_Logging_Limit_Reached</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Memory_Presence_Detected</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Memory_Configuration_Error</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Memory_Spare</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Memory_Memory_Automatically_Throttled</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Memory_Critical_Overtemperature</b></dt> 
<dd>Defaults to Critical.</dd>
</dl> <dl> 
<dt><b>IPMI_Memory_State</b></dt> 
<dd>The following states correspond to Memory sensors that report an assertion or deassertion.</dd>
</dl> <dl> 
<dt><b>IPMI_Memory_State_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Memory_State_Deasserted</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Memory_State_Asserted</b></dt> 
<dd>Defaults to Critical.</dd>
</dl> <dl> 
<dt><b>IPMI_Memory_Transition_Severity</b></dt> 
<dd>The following states correspond to Memory sensors that report on device severity.</dd>
</dl> <dl> 
<dt><b>IPMI_Memory_Transition_Severity_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Memory_Transition_Severity_Transition_To_OK</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Memory_Transition_Severity_Transition_To_Non_Critical_From_OK</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Memory_Transition_Severity_Transition_To_Critical_From_Less_Severe</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Memory_Transition_Severity_Transition_To_Non_Recoverable_From_Less_Severe</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Memory_Transition_Severity_Transition_To_Non_Critical_From_More_Severe</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Memory_Transition_Severity_Transition_To_Critical_From_Non_Recoverable</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Memory_Transition_Severity_Transition_To_Non_Recoverable</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Memory_Transition_Severity_Monitor</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Memory_Transition_Severity_Informational</b></dt> 
<dd>Defaults to Nominal.</dd>
</dl> <dl> 
<dt><b>IPMI_Memory_Redundancy</b></dt> 
<dd>The following states correspond to Cooling Device sensors that report on redundancy.</dd>
</dl> <dl> 
<dt><b>IPMI_Memory_Redundancy_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Memory_Redundancy_Fully_Redundant</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Memory_Redundancy_Redundancy_Lost</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Memory_Redundancy_Redundancy_Degraded</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Memory_Redundancy_Non_Redundant_Sufficient_Resources_From_Redundant</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Memory_Redundancy_Non_Redundant_Sufficient_Resources_From_Insufficient_Redundancy</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Memory_Redundancy_Non_Redundant_Insufficient_Resources</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Memory_Redundancy_Redundancy_Degraded_From_Fully_Redundant</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Memory_Redundancy_Redundancy_Degraded_From_Non_Redundant</b></dt> 
<dd>Defaults to Warning.</dd>
</dl> <dl> 
<dt><b>IPMI_Drive_Slot</b></dt> 
<dd>The following states correspond to Drive Slot sensors w/ Drive Slot specific output states.</dd>
</dl> <dl> 
<dt><b>IPMI_Drive_Slot_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Drive_Slot_Drive_Presence</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Drive_Slot_Drive_Fault</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Drive_Slot_Predictive_Failure</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Drive_Slot_Hot_Spare</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Drive_Slot_Consistency_Check_Parity_Check_In_Progress</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Drive_Slot_In_Critical_Array</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Drive_Slot_In_Failed_Array</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Drive_Slot_Rebuild_Remap_In_Progress</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Drive_Slot_Rebuild_Remap_Aborted</b></dt> 
<dd>Defaults to Critical.</dd>
</dl> <dl> 
<dt><b>IPMI_Drive_Slot_State</b></dt> 
<dd>The following states correspond to Drive Slot sensors that report an assertion or deassertion.</dd>
</dl> <dl> 
<dt><b>IPMI_Drive_Slot_State_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Drive_Slot_State_Deasserted</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Drive_Slot_State_Asserted</b></dt> 
<dd>Defaults to Nominal.</dd>
</dl> <dl> 
<dt><b>IPMI_Drive_Slot_Predictive_Failure</b></dt> 
<dd>The following states correspond to Drive_Slot sensors that report a predictive failure assertion or deassertion.</dd>
</dl> <dl> 
<dt><b>IPMI_Drive_Slot_Predictive_Failure_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Drive_Slot_Predictive_Failure_Deasserted</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Drive_Slot_Predictive_Failure_Asserted</b></dt> 
<dd>Defaults to Critical.</dd>
</dl> <dl> 
<dt><b>IPMI_Drive_Slot_Device_Present</b></dt> 
<dd>The following states correspond to Drive Slot sensors that report on device installation.</dd>
</dl> <dl> 
<dt><b>IPMI_Drive_Slot_Device_Present_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Drive_Slot_Device_Present_Device_Removed_Device_Absent</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Drive_Slot_Device_Present_Device_Inserted_Device_Present</b></dt> 
<dd>Defaults to Nominal.</dd>
</dl> <dl> 
<dt><b>IPMI_POST_Memory_Resize_State</b></dt> 
<dd>The following states correspond to POST Memory Resize sensors that report an assertion or deassertion.</dd>
</dl> <dl> 
<dt><b>IPMI_POST_Memory_Resize_State_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_POST_Memory_Resize_State_Deasserted</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_POST_Memory_Resize_State_Asserted</b></dt> 
<dd>Defaults to Warning.</dd>
</dl> <dl> 
<dt><b>IPMI_System_Firmware_Progress</b></dt> 
<dd>The following states correspond to System Firmware Progress sensors w/ System Firmware Progress specific output states.</dd>
</dl> <dl> 
<dt><b>IPMI_System_Firmware_Progress_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_System_Firmware_Progress_System_Firmware_Error</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_System_Firmware_Progress_System_Firmware_Hang</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_System_Firmware_Progress_System_Firmware_Progress</b></dt> 
<dd>Defaults to Nominal.</dd>
</dl> <dl> 
<dt><b>IPMI_System_Firmware_Progress_Transition_Severity</b></dt> 
<dd>The following states correspond to System Firmware Progress sensors that report on device severity.</dd>
</dl> <dl> 
<dt><b>IPMI_System_Firmware_Progress_Transition_Severity_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_System_Firmware_Progress_Transition_Severity_Transition_To_OK</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_System_Firmware_Progress_Transition_Severity_Transition_To_Non_Critical_From_OK</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_System_Firmware_Progress_Transition_Severity_Transition_To_Critical_From_Less_Severe</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_System_Firmware_Progress_Transition_Severity_Transition_To_Non_Recoverable_From_Less_Severe</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_System_Firmware_Progress_Transition_Severity_Transition_To_Non_Critical_From_More_Severe</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_System_Firmware_Progress_Transition_Severity_Transition_To_Critical_From_Non_Recoverable</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_System_Firmware_Progress_Transition_Severity_Transition_To_Non_Recoverable</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_System_Firmware_Progress_Transition_Severity_Monitor</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_System_Firmware_Progress_Transition_Severity_Informational</b></dt> 
<dd>Defaults to Nominal.</dd>
</dl> <dl> 
<dt><b>IPMI_Event_Logging_Disabled</b></dt> 
<dd>The following states correspond to Event Logging Disabled sensors w/</dd>
</dl> <dl> 
<dt><b>IPMI_Event_Logging_Disabled_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Event_Logging_Disabled_Correctable_Memory_Error_Logging_Disabled</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Event_Logging_Disabled_Event_Type_Logging_Disabled</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Event_Logging_Disabled_Log_Area_Reset_Cleared</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Event_Logging_Disabled_All_Event_Logging_Disabled</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Event_Logging_Disabled_SEL_Full</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Event_Logging_Disabled_SEL_Almost_Full</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Event_Logging_Disabled_Correctable_Machine_Check_Error_Logging_Disabled</b></dt> 
<dd>Defaults to Critical.</dd>
</dl> <dl> 
<dt><b>IPMI_System_Event</b></dt> 
<dd>The following states correspond to System Event sensors w/ System Event specific output states.</dd>
</dl> <dl> 
<dt><b>IPMI_System_Event_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_System_Event_System_Reconfigured</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_System_Event_OEM_System_Boot_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_System_Event_Undetermined_System_Hardware_Failure</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_System_Event_Entry_Added_To_Auxiliary_Log</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_System_Event_PEF_Action</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_System_Event_Timestamp_Clock_Sync</b></dt> 
<dd>Defaults to Warning.</dd>
</dl> <dl> 
<dt><b>IPMI_System_Event_Transition_State</b></dt> 
<dd>The following states correspond to System Event sensors that report a transition state.</dd>
</dl> <dl> 
<dt><b>IPMI_System_Event_Transition_State_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_System_Event_Transition_State_Active</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_System_Event_Transition_State_Idle</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_System_Event_Transition_State_Busy</b></dt> 
<dd>Defaults to Nominal.</dd>
</dl> <dl> 
<dt><b>IPMI_System_Event_State</b></dt> 
<dd>The following states correspond to System Event sensors that report an assertion or deassertion.</dd>
</dl> <dl> 
<dt><b>IPMI_System_Event_State_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_System_Event_State_Deasserted</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_System_Event_State_Asserted</b></dt> 
<dd>Defaults to Warning.</dd>
</dl> <dl> 
<dt><b>IPMI_Critical_Interrupt</b></dt> 
<dd>The following states correspond to Critical Interrupt sensors w/ Critical Interrupt specific output states.</dd>
</dl> <dl> 
<dt><b>IPMI_Critical_Interrupt_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Critical_Interrupt_Front_Panel_NMI_Diagnostic_Interrupt</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Critical_Interrupt_Bus_Timeout</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Critical_Interrupt_IO_Channel_Check_NMI</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Critical_Interrupt_Software_NMI</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Critical_Interrupt_PCI_PERR</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Critical_Interrupt_PCI_SERR</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Critical_Interrupt_EISA_Fail_Safe_Timeout</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Critical_Interrupt_Bus_Correctable_Error</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Critical_Interrupt_Bus_Uncorrectable_Error</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Critical_Interrupt_Fatal_NMI</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Critical_Interrupt_Bus_Fatal_Error</b></dt> 
<dd>Defaults to Critical. <b>IPMI_Critical_Interrupt_Bus_Degraded</b> Defaults to Warning.</dd>
</dl> <dl> 
<dt><b>IPMI_Button_Switch</b></dt> 
<dd>The following states correspond to Button/Switch sensors w/ Button/Switch specific output states.</dd>
</dl> <dl> 
<dt><b>IPMI_Button_Switch_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Button_Switch_Power_Button_Pressed</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Button_Switch_Sleep_Button_Pressed</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Button_Switch_Reset_Button_Pressed</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Button_Switch_FRU_Latch_Open</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Button_Switch_FRU_Service_Request_Button</b></dt> 
<dd>Defaults to Warning.</dd>
</dl> <dl> 
<dt><b>IPMI_Button_Switch_State</b></dt> 
<dd>The following states correspond to Button/Switch sensors that report an assertion or deassertion.</dd>
</dl> <dl> 
<dt><b>IPMI_Button_Switch_State_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Button_Switch_State_Deasserted</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Button_Switch_State_Asserted</b></dt> 
<dd>Defaults to Nominal.</dd>
</dl> <dl> 
<dt><b>IPMI_Button_Switch_Transition_Severity</b></dt> 
<dd>The following states correspond to Button/Switch sensors that report on device severity.</dd>
</dl> <dl> 
<dt><b>IPMI_Button_Switch_Transition_Severity_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Button_Switch_Transition_Severity_Transition_To_OK</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Button_Switch_Transition_Severity_Transition_To_Non_Critical_From_OK</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Button_Switch_Transition_Severity_Transition_To_Critical_From_Less_Severe</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Button_Switch_Transition_Severity_Transition_To_Non_Recoverable_From_Less_Severe</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Button_Switch_Transition_Severity_Transition_To_Non_Critical_From_More_Severe</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Button_Switch_Transition_Severity_Transition_To_Critical_From_Non_Recoverable</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Button_Switch_Transition_Severity_Transition_To_Non_Recoverable</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Button_Switch_Transition_Severity_Monitor</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Button_Switch_Transition_Severity_Informational</b></dt> 
<dd>Defaults to Nominal.</dd>
</dl> <dl> 
<dt><b>IPMI_Module_Board_State</b></dt> 
<dd>The following states correspond to Module/Board sensors that report an assertion or deassertion.</dd>
</dl> <dl> 
<dt><b>IPMI_Module_Board_State_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Module_Board_State_Deasserted</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Module_Board_State_Asserted</b></dt> 
<dd>Defaults to Critical.</dd>
</dl> <dl> 
<dt><b>IPMI_Module_Board_Device_Present</b></dt> 
<dd>The following states correspond to Module/Board sensors that report on device installation.</dd>
</dl> <dl> 
<dt><b>IPMI_Module_Board_Device_Present_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Module_Board_Device_Present_Device_Removed_Device_Absent</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Module_Board_Device_Present_Device_Inserted_Device_Present</b></dt> 
<dd>Defaults to Nominal.</dd>
</dl> <dl> 
<dt><b>IPMI_Chassis_Transition_Severity</b></dt> 
<dd>The following states correspond to Chassis sensors that report on device severity.</dd>
</dl> <dl> 
<dt><b>IPMI_Chassis_Transition_Severity_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Chassis_Transition_Severity_Transition_To_OK</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Chassis_Transition_Severity_Transition_To_Non_Critical_From_OK</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Chassis_Transition_Severity_Transition_To_Critical_From_Less_Severe</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Chassis_Transition_Severity_Transition_To_Non_Recoverable_From_Less_Severe</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Chassis_Transition_Severity_Transition_To_Non_Critical_From_More_Severe</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Chassis_Transition_Severity_Transition_To_Critical_From_Non_Recoverable</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Chassis_Transition_Severity_Transition_To_Non_Recoverable</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Chassis_Transition_Severity_Monitor</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Chassis_Transition_Severity_Informational</b></dt> 
<dd>Defaults to Nominal.</dd>
</dl> <dl> 
<dt><b>IPMI_Chip_Set_Transition_Severity</b></dt> 
<dd>The following states correspond to Chip Set sensors that report on device severity.</dd>
</dl> <dl> 
<dt><b>IPMI_Chip_Set_Transition_Severity_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Chip_Set_Transition_Severity_Transition_To_OK</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Chip_Set_Transition_Severity_Transition_To_Non_Critical_From_OK</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Chip_Set_Transition_Severity_Transition_To_Critical_From_Less_Severe</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Chip_Set_Transition_Severity_Transition_To_Non_Recoverable_From_Less_Severe</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Chip_Set_Transition_Severity_Transition_To_Non_Critical_From_More_Severe</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Chip_Set_Transition_Severity_Transition_To_Critical_From_Non_Recoverable</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Chip_Set_Transition_Severity_Transition_To_Non_Recoverable</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Chip_Set_Transition_Severity_Monitor</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Chip_Set_Transition_Severity_Informational</b></dt> 
<dd>Defaults to Nominal.</dd>
</dl> <dl> 
<dt><b>IPMI_Cable_Interconnect</b></dt> 
<dd>The following states correspond to Cable/Interconnect sensors w/ Cable/Interconnect specific output states.</dd>
</dl> <dl> 
<dt><b>IPMI_Cable_Interconnect_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Cable_Interconnect_Is_Connected</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Cable_Interconnect_Configuration_Error</b></dt> 
<dd>Defaults to Critical.</dd>
</dl> <dl> 
<dt><b>IPMI_Cable_Interconnect_Transition_Severity</b></dt> 
<dd>The following states correspond to Cable/Interconnect sensors that report on device severity.</dd>
</dl> <dl> 
<dt><b>IPMI_Cable_Interconnect_Transition_Severity_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Cable_Interconnect_Transition_Severity_Transition_To_OK</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Cable_Interconnect_Transition_Severity_Transition_To_Non_Critical_From_OK</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Cable_Interconnect_Transition_Severity_Transition_To_Critical_From_Less_Severe</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Cable_Interconnect_Transition_Severity_Transition_To_Non_Recoverable_From_Less_Severe</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Cable_Interconnect_Transition_Severity_Transition_To_Non_Critical_From_More_Severe</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Cable_Interconnect_Transition_Severity_Transition_To_Critical_From_Non_Recoverable</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Cable_Interconnect_Transition_Severity_Transition_To_Non_Recoverable</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Cable_Interconnect_Transition_Severity_Monitor</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Cable_Interconnect_Transition_Severity_Informational</b></dt> 
<dd>Defaults to Nominal.</dd>
</dl> <dl> 
<dt><b>IPMI_Boot_Error</b></dt> 
<dd>The following states correspond to Boot Error sensors w/ Boot Error specific output states.</dd>
</dl> <dl> 
<dt><b>IPMI_Boot_Error_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Boot_Error_No_Bootable_Media</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Boot_Error_Non_Bootable_Diskette_Left_In_Drive</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Boot_Error_PXE_Server_Not_Found</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Boot_Error_Invalid_Boot_Sector</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Boot_Error_Timeout_Waiting_For_User_Selection_Of_Boot_Source</b></dt> 
<dd>Defaults to Warning.</dd>
</dl> <dl> 
<dt><b>IPMI_Boot_Error_State</b></dt> 
<dd>The following states correspond to Boot Error sensors that report an assertion or deassertion.</dd>
</dl> <dl> 
<dt><b>IPMI_Boot_Error_State_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Boot_Error_State_Deasserted</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Boot_Error_State_Asserted</b></dt> 
<dd>Defaults to Critical.</dd>
</dl> <dl> 
<dt><b>IPMI_Boot_Error_Transition_Severity</b></dt> 
<dd>The following states correspond to Boot Error sensors that report on device severity.</dd>
</dl> <dl> 
<dt><b>IPMI_Boot_Error_Transition_Severity_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Boot_Error_Transition_Severity_Transition_To_OK</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Boot_Error_Transition_Severity_Transition_To_Non_Critical_From_OK</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Boot_Error_Transition_Severity_Transition_To_Critical_From_Less_Severe</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Boot_Error_Transition_Severity_Transition_To_Non_Recoverable_From_Less_Severe</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Boot_Error_Transition_Severity_Transition_To_Non_Critical_From_More_Severe</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Boot_Error_Transition_Severity_Transition_To_Critical_From_Non_Recoverable</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Boot_Error_Transition_Severity_Transition_To_Non_Recoverable</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Boot_Error_Transition_Severity_Monitor</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Boot_Error_Transition_Severity_Informational</b></dt> 
<dd>Defaults to Nominal.</dd>
</dl> <dl> 
<dt><b>IPMI_OS_Boot</b></dt> 
<dd>The following states correspond to OS Boot sensors w/ OS Boot specific output events.</dd>
</dl>
<p><b>IPMI_OS_Boot_No_Event</b> Defaults to Nominal. <b>IPMI_OS_Boot_A_Boot_Completed</b> Defaults to Nominal. <b>IPMI_OS_Boot_C_Boot_Completed</b> Defaults to Nominal. <b>IPMI_OS_Boot_PXE_Boot_Completed</b> Defaults to Nominal. <b>IPMI_OS_Boot_Diagnostic_Boot_Completed</b> Defaults to Nominal. <b>IPMI_OS_Boot_CD_ROM_Boot_Completed</b> Defaults to Nominal. <b>IPMI_OS_Boot_ROM_Boot_Completed</b> Defaults to Nominal. <b>IPMI_OS_Boot_Boot_Completed_Boot_Device_Not_Specified</b> Defaults to Warning. <b>IPMI_OS_Boot_Base_OS_Hypervisor_Installation_Started</b> Defaults to Nominal. <b>IPMI_OS_Boot_Base_OS_Hypervisor_Installation_Completed</b> Defaults to Nominal. <b>IPMI_OS_Boot_Base_OS_Hypervisor_Installation_Aborted</b> Defaults to Warning. <b>IPMI_OS_Boot_Base_OS_Hypervisor_Installation_Failed</b> Defaults to Critical.</p>
<dl> 
<dt><b>IPMI_OS_Critical_Stop_State</b></dt> 
<dd>The following states correspond to OS Critical Stop sensors that report an assertion or deassertion.</dd>
</dl> <dl> 
<dt><b>IPMI_OS_Critical_Stop_State_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_OS_Critical_Stop_State_Deasserted</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_OS_Critical_Stop_State_Asserted</b></dt> 
<dd>Defaults to Critical.</dd>
</dl> <dl> 
<dt><b>IPMI_Slot_Connector</b></dt> 
<dd>The following states correspond to Slot Connector sensors w/ Slot Connector specific output states.</dd>
</dl> <dl> 
<dt><b>IPMI_Slot_Connector_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Slot_Connector_Fault_Status_Asserted</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Slot_Connector_Identify_Status_Asserted</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Slot_Connector_Slot_Connector_Device_Installed_Attached</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Slot_Connector_Slot_Connector_Ready_For_Device_Installation</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Slot_Connector_Slot_Connector_Ready_For_Device_Removal</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Slot_Connector_Slot_Power_Is_Off</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Slot_Connector_Slot_Connector_Device_Removal_Request</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Slot_Connector_Interlock_Asserted</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Slot_Connector_Slot_Is_Disabled</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Slot_Connector_Slot_Holds_Spare_Device</b></dt> 
<dd>Defaults to Nominal.</dd>
</dl> <dl> 
<dt><b>IPMI_Slot_Connector_Transition_Severity</b></dt> 
<dd>The following states correspond to Slot Connector sensors that report on device severity.</dd>
</dl> <dl> 
<dt><b>IPMI_Slot_Connector_Transition_Severity_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Slot_Connector_Transition_Severity_Transition_To_OK</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Slot_Connector_Transition_Severity_Transition_To_Non_Critical_From_OK</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Slot_Connector_Transition_Severity_Transition_To_Critical_From_Less_Severe</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Slot_Connector_Transition_Severity_Transition_To_Non_Recoverable_From_Less_Severe</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Slot_Connector_Transition_Severity_Transition_To_Non_Critical_From_More_Severe</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Slot_Connector_Transition_Severity_Transition_To_Critical_From_Non_Recoverable</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Slot_Connector_Transition_Severity_Transition_To_Non_Recoverable</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Slot_Connector_Transition_Severity_Monitor</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Slot_Connector_Transition_Severity_Informational</b></dt> 
<dd>Defaults to Nominal.</dd>
</dl> <dl> 
<dt><b>IPMI_System_ACPI_Power_State</b></dt> 

</dl> <dl> 
<dt><b>IPMI_System_ACPI_Power_State_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_System_ACPI_Power_State_S0_G0</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_System_ACPI_Power_State_S1</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_System_ACPI_Power_State_S2</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_System_ACPI_Power_State_S3</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_System_ACPI_Power_State_S4</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_System_ACPI_Power_State_S5_G2</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_System_ACPI_Power_State_S4_S5_Soft_Off</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_System_ACPI_Power_State_G3_Mechanical_Off</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_System_ACPI_Power_State_Sleeping_in_an_S1_S2_or_S3_States</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_System_ACPI_Power_State_G1_Sleeping</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_System_ACPI_Power_State_S5_Entered_By_Override</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_System_ACPI_Power_State_Legacy_ON_State</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_System_ACPI_Power_State_Legacy_OFF_State</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_System_ACPI_Power_State_Unspecified</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_System_ACPI_Power_State_Unknown</b></dt> 
<dd>Defaults to Critical.</dd>
</dl> <dl> 
<dt><b>IPMI_Watchdog2</b></dt> 
<dd>The following states correspond to Watchdog 2 sensors w/ Watchdog 2 specific output states.</dd>
</dl> <dl> 
<dt><b>IPMI_Watchdog2_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Watchdog2_Timer_Expired</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Watchdog2_Hard_Reset</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Watchdog2_Power_Down</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Watchdog2_Power_Cycle</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Watchdog2_Reserved1</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Watchdog2_Reserved2</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Watchdog2_Reserved3</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Watchdog2_Reserved4</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Watchdog2_Timer_Interrupt</b></dt> 
<dd>Defaults to Warning.</dd>
</dl> <dl> 
<dt><b>IPMI_Platform_Alert_State</b></dt> 
<dd>The following states correspond to Platform Alert sensors that report an assertion or deassertion.</dd>
</dl> <dl> 
<dt><b>IPMI_Platform_Alert_State_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Platform_Alert_State_Deasserted</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Platform_Alert_State_Asserted</b></dt> 
<dd>Defaults to Critical.</dd>
</dl> <dl> 
<dt><b>IPMI_Entity_Presence</b></dt> 
<dd>The following states correspond to Entity Presence sensors w/ Entity Presence specific output states.</dd>
</dl> <dl> 
<dt><b>IPMI_Entity_Presence_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Entity_Presence_Entity_Present</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Entity_Presence_Entity_Absent</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Entity_Presence_Entity_Disabled</b></dt> 
<dd>Defaults to Critical.</dd>
</dl> <dl> 
<dt><b>IPMI_Entity_Presence_Device_Present</b></dt> 
<dd>The following states correspond to Entity Presence sensors that report on device installation.</dd>
</dl> <dl> 
<dt><b>IPMI_Entity_Presence_Device_Present_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Entity_Presence_Device_Present_Device_Removed_Device_Absent</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Entity_Presence_Device_Present_Device_Inserted_Device_Present</b></dt> 
<dd>Defaults to Nominal.</dd>
</dl> <dl> 
<dt><b>IPMI_Management_Subsystem_Health</b></dt> 
<dd>The following states correspond to Management Subsystem Health sensors w/ Management Subsystem Health specific output states.</dd>
</dl> <dl> 
<dt><b>IPMI_Management_Subsystem_Health_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Management_Subsystem_Health_Sensor_Access_Degraded_Or_Unavailable</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Management_Subsystem_Health_Controller_Access_Degraded_Or_Unavailable</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Management_Subsystem_Health_Management_Controller_Off_Line</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Management_Subsystem_Health_Management_Controller_Unavailable</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Management_Subsystem_Health_Sensor_Failure</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Management_Subsystem_Health_FRU_Failure</b></dt> 
<dd>Defaults to Critical.</dd>
</dl> <dl> 
<dt><b>IPMI_Battery</b></dt> 
<dd>The following states correspond to Battery sensors w/ Battery specific output states.</dd>
</dl> <dl> 
<dt><b>IPMI_Battery_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Battery_Battery_Low</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Battery_Battery_Failed</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Battery_Battery_Presence_Detected</b></dt> 
<dd>Defaults to Nominal.</dd>
</dl> <dl> 
<dt><b>IPMI_Session_Audit</b></dt> 
<dd>The following states correspond to Session Audit sensors w/ Session_Audit specific output states.</dd>
</dl> <dl> 
<dt><b>IPMI_Version_Change_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Version_Change_Hardware_Change_Detected_With_Associated_Entity</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Version_Change_Firmware_Or_Software_Change_Detected_With_Associated_Entity</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_Version_Change_Hardware_Incompatability_Detected_With_Associated_Entity</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Version_Change_Firmware_Or_Software_Incompatability_Detected_With_Associated_Entity</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Version_Change_Entity_Is_Of_An_Invalid_Or_Unsupported_Hardware_Version</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Version_Change_Entity_Contains_An_Invalid_Or_Unsupported_Firmware_Or_Software_Version</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_Version_Change_Hardware_Change_Detected_With_Associated_Entity_Was_Successful</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_Version_Change_Software_Or_FW_Change_Detected_With_Associated_Entity_Was_Successful</b></dt> 
<dd>Defaults to Nominal.</dd>
</dl> <dl> 
<dt><b>IPMI_FRU_State</b></dt> 
<dd>The following states correspond to FRU State sensors w/ FRU State specific output states.</dd>
</dl> <dl> 
<dt><b>IPMI_FRU_State_No_Event</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_FRU_State_FRU_Not_Installed</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_FRU_State_FRU_Inactive</b></dt> 
<dd>Defaults to Critical.</dd> 
<dt><b>IPMI_FRU_State_FRU_Activation_Requested</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_FRU_State_FRU_Activation_In_Progress</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_FRU_State_FRU_Active</b></dt> 
<dd>Defaults to Nominal.</dd> 
<dt><b>IPMI_FRU_State_FRU_Deactivation_Requested</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_FRU_State_FRU_Deactivation_In_Progress</b></dt> 
<dd>Defaults to Warning.</dd> 
<dt><b>IPMI_FRU_State_FRU_Communication_Lost</b></dt> 
<dd>Defaults to Critical.</dd>
</dl> <dl> 
<dt><b>IPMI_OEM</b></dt> 
<dd>The following configuration options can be used to configure OEM specific interpretations. Users should be aware that both <b>IPMI_OEM_Bitmask</b> and <b>IPMI_OEM_Value</b> can be configured for an identical <i>Manufacturer-ID</i>, <i>Product-ID</i>, <i>Event-Reading-Type-Code</i>, and <i>Sensor-Type</i> combination. All interpretations rules for a specific combination are iterated through and the worst resulting sensor state is returned (i.e. Warning &lt; Nominal, Critical &lt; Warning). If no match is found, no sensor state is returned for the OEM sensor reading. For each of the configuration options below, <i>&lt;Manufacturer-ID&gt;</i> is the numeric IANA manufacturer ID for the manufacturer in question. The <i>&lt;Product-ID&gt;</i> is one or more numeric IDs representing the manufacturer's product. The <i>&lt;Product-ID&gt;</i> can be listed as a single numeric number (e.g. 1234), a range of IDs separated by a dash (e.g. 12-20), or a list of specific product IDs separated by a plus (e.g. 12+19+22). Both the <i>Manufacturer-ID</i> and <i>Product-ID</i> can be found using <b><a href="/docs/linux/man/8-bmc-info/">bmc-info</a>(8).</b> Multiple <i>&lt;Manufacturer-ID&gt;</i> and <i>&lt;Product-ID&gt;</i> pairs can be input separated by commas. The <i>Event-Reading-Type-Code</i> and <i>Sensor-Type</i> need not be OEM types. They may be non-OEM types and used to provide interpretation rules for sensors that may be behaving outside the standard of the IPMI specification.</dd>
</dl> <dl> 
<dt><b>IPMI_OEM_Bitmask</b> <i>&lt;Manufacturer-ID&gt;</i>:<i>&lt;Product-ID&gt;</i>,... <i>Event-Reading-Type-Code</i> <i>Sensor-Type</i> <i>Sensor-Event-Bitmask</i> <i>State</i></dt> 
<dd><b>IPMI_OEM_Bitmask</b> can be used to configure a state interpretation for a specific <i>Manufacturer-ID</i>, <i>Product-ID</i>, <i>Event-Reading-Type-Code</i>, and <i>Sensor-Type</i> combination and a specific bitmask of the <i>Sensor-Event</i>. The state will be accepted as the sensor interpretation if the inputted bitmask ANDed with the actual sensor event bitmask reading is true. As a special case, the state will be accepted if the inputted bitmask and the actual sensor event bitmask are both 0. In other words, if no events happened, an OEM interpretation can be configured for this case by inputing a bitmask of 0x0000.</dd> 
<dt><b>IPMI_OEM_Value</b> <i>&lt;Manufacturer-ID&gt;</i>:<i>&lt;Product-ID&gt;</i>,... <i>Event-Reading-Type-Code</i> <i>Sensor-Type</i> <i>Sensor-Event-Bitmask-Value</i> <i>State</i></dt> 
<dd><b>IPMI_OEM_Value</b> can be used to configure a state interpretation for a specific <i>Manufacturer-ID</i>, <i>Product-ID</i>, <i>Event-Reading-Type-Code</i>, and <i>Sensor-Type</i> combination and a specific value for the <i>Sensor-Event-Bitmask</i>. The state will be accepted as the sensor interpretation if the inputted bitmask value is equal to the actual sensor event bitmask reading.</dd>
</dl> <h2>FILES</h2>
<p>/etc/freeipmi//freeipmi_interpret_sensor.conf</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;freeipmi-users@gnu.org&gt; or &lt;freeipmi-devel@gnu.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2007-2015 Lawrence Livermore National Security, LLC.</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3 of the License, or (at your option) any later version.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-libfreeipmi/">libfreeipmi</a>(3), <a href="/docs/linux/man/3-libipmimonitoring/">libipmimonitoring</a>(3), <a href="/docs/linux/man/8-ipmi-sensors/">ipmi-sensors</a>(8)</p>
<p>http://www.gnu.org/software/freeipmi/</p>
