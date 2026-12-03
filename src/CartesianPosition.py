import copy
import robot_controller
from typing import Self

# - Modified by Charle Bennington on 9/16/2026

class CartesianPosition():

    def get_current(robot : robot_controller.robot):
        return CartesianPosition.to_cart(robot.read_current_cartesian_pose())


    def to_cart(inp_list : list[float] , **kwargs) -> Self:
        return CartesianPosition(
            inp_list[0],
            inp_list[1],
            inp_list[2],
            inp_list[3],
            inp_list[4],
            inp_list[5],
            **kwargs
        )

    def __str__(self) -> str:
        return (
            f"CartesianPosition(x={self.x:.2f}, y={self.y:.2f}, z={self.z:.2f}, "
            f"w={self.w:.2f}, p={self.p:.2f}, r={self.r:.2f} )"
        )

    def __init__(self ,
        x: float,
        y: float,
        z: float,
        w: float,
        p: float,
        r: float,
    ):
        self.x = x
        self.y = y
        self.z = z
        self.w = w
        self.p = p
        self.r = r
        if self.w > 179.9 or self.w < -179.9:
            raise Warning(f"W, P and R should be in the range of [-179.9, 179.9], got {self.w}")
        if self.p > 179.9 or self.p < -179.9:
            raise Warning(f"W, P and R should be in the range of [-179.9, 179.9], got {self.p}")
        if self.r > 179.9 or self.r < -179.9:
            raise Warning(f"W, P and R should be in the range of [-179.9, 179.9], got {self.r}")

       


    def move_to(self , crx10 : robot_controller.robot):
        crx10.write_cartesian_position([
            self.x,
            self.y,
            self.z,
            self.w,
            self.p,
            self.r 
        ])
        