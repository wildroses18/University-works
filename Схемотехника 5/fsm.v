`timescale 1ns / 1ps

module fsm(
    input clk, valid_in,
    input signed [7:0] data_in, 
    output reg signed [7:0] data_out,
    output reg valid_out, err
);

localparam RESET = 0, WAIT_A = 1, WAIT_B = 2, RESULT = 3;

reg [1:0] state = 0;

reg signed [7:0] reg_a, reg_b;

always@(posedge clk)
begin
    case(state)
        RESET:
            begin
                reg_a <= 0; reg_b <= 0;
                valid_out <= 0;
                data_out <= 0;
                err <= 0;
                state <= WAIT_A;
            end
        WAIT_A:
            begin
                if(valid_in)
                    begin
                        reg_a <= data_in;
                        state <= WAIT_B;
                    end
            end
        WAIT_B:
            begin
                if(valid_in)
                    begin
                        reg_b <= data_in;
                        state <= RESULT;
                    end
            end
        RESULT:
            begin
                if (reg_b != 0)
                    data_out <= reg_a/reg_b;
                else
                    err <= 1;
                valid_out <= 1;
                state <= RESET;
            end
     endcase
end

endmodule
