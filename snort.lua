HOME_NET = '192.168.xx.xx'. #your Ip address 
EXTERNAL_NET = '!$HOME_NET'






ips =
{
    mode = inline,
    rules = [[
        include /etc/snort/rules/local.rules
     ]]
}

